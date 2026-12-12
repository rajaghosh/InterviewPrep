"""
openAiCode_langchain - use the Codex CLI as a LangChain chat model (no API key needed).

ChatCodex works wherever LangChain expects a chat model: chains (prompt | llm | parser),
agents with tools (langchain.agents.create_agent), LangGraph graphs, with_structured_output,
and LangSmith tracing. It is the Codex counterpart of ChatClaudeCode in claudeCode_langchain.py,
built on openAiCode_key.py.

    from openAiCode_langchain import ChatCodex

    llm = ChatCodex()                         # or ChatCodex(model="...", effort="low")
    print(llm.invoke("What is RAG?").content)

Needs LangChain (Python 3.10+):  pip install langchain langgraph
"""

import json
import uuid
from collections.abc import Sequence
from typing import Any

from langchain_core.language_models.chat_models import BaseChatModel
from langchain_core.messages import AIMessage, BaseMessage, HumanMessage, SystemMessage, ToolMessage
from langchain_core.outputs import ChatGeneration, ChatResult
from langchain_core.utils.function_calling import convert_to_openai_tool
from pydantic import ConfigDict

from openAiCode_key import DEFAULT_SYSTEM_PROMPT, DEFAULT_TIMEOUT, run_codex

__all__ = ["ChatCodex"]


def _tool_reply_schema(tool_names: list[str]) -> dict:
    """The shape Codex must reply in when tools are bound (enforced by Codex's --output-schema option).

    OpenAI's strict mode doesn't allow free-form objects, so each tool's arguments come back as a
    JSON string, which is parsed afterwards. The tool name must be one of the bound tools.
    """
    return {
        "type": "object",
        "properties": {
            "content": {"type": "string"},
            "tool_calls": {
                "type": "array",
                "items": {
                    "type": "object",
                    "properties": {
                        "name": {"type": "string", "enum": tool_names},
                        "args": {"type": "string", "description": "The tool's arguments as a JSON object, encoded as a string."},
                    },
                    "required": ["name", "args"],
                    "additionalProperties": False,
                },
            },
        },
        "required": ["content", "tool_calls"],
        "additionalProperties": False,
    }


class ChatCodex(BaseChatModel):
    """LangChain chat model that answers through the Codex CLI.

    There are no temperature or top_p settings: Codex has no option for them. Passing them raises an
    error rather than being silently ignored. Use effort to change how hard the model thinks.
    """

    model_config = ConfigDict(extra="forbid")

    model: str | None = None
    """OpenAI model name that Codex accepts. None uses Codex's default model."""
    effort: str | None = None
    """How hard the model thinks: "none", "minimal", "low", "medium", "high", "xhigh" or "max". None uses the default."""
    timeout: float = DEFAULT_TIMEOUT
    """Seconds to wait for each answer."""

    @property
    def _llm_type(self) -> str:
        return "codex-cli"

    @property
    def _identifying_params(self) -> dict[str, Any]:
        return {"model": self.model, "effort": self.effort}

    def bind_tools(self, tools: Sequence[Any], *, tool_choice: Any = None, **kwargs: Any):
        """Let the model call these tools. Used by create_agent, LangGraph's ToolNode and with_structured_output."""
        return self.bind(tools=[convert_to_openai_tool(t) for t in tools], tool_choice=tool_choice, **kwargs)

    def _generate(
        self,
        messages: list[BaseMessage],
        stop: list[str] | None = None,
        run_manager: Any = None,
        tools: list[dict] | None = None,
        tool_choice: Any = None,
        **kwargs: Any,
    ) -> ChatResult:
        system_prompt = "\n\n".join(_text(m.content) for m in messages if isinstance(m, SystemMessage))
        conversation = _render([m for m in messages if not isinstance(m, SystemMessage)])
        options = dict(
            system_prompt=system_prompt or DEFAULT_SYSTEM_PROMPT,
            model=self.model,
            effort=self.effort,
            timeout=self.timeout,
        )

        choice = _tool_choice(tool_choice)
        if tools and choice != "none":
            specs = [t.get("function", t) for t in tools]
            data = run_codex(_tools_prompt(specs, choice) + "\n\n" + conversation,
                             json_schema=_tool_reply_schema([s["name"] for s in specs]), **options)
            reply = _tool_reply(data)
            message = AIMessage(
                content=_cut_at_stop(reply["content"], stop),
                tool_calls=reply["tool_calls"],
                usage_metadata=_usage(data),
                response_metadata=_metadata(self.model, called_tools=bool(reply["tool_calls"])),
            )
        else:
            data = run_codex(conversation, **options)
            message = AIMessage(
                content=_cut_at_stop(data.get("result", ""), stop),
                usage_metadata=_usage(data),
                response_metadata=_metadata(self.model, called_tools=False),
            )

        return ChatResult(generations=[ChatGeneration(message=message)])


def _text(content: Any) -> str:
    """Plain text from a message's content (a string, or a list of content blocks)."""
    if isinstance(content, str):
        return content
    parts = []
    for block in content or []:
        if isinstance(block, str):
            parts.append(block)
        elif isinstance(block, dict) and block.get("type") == "text":
            parts.append(block.get("text", ""))
    return "\n".join(parts)


def _render(messages: list[BaseMessage]) -> str:
    """Turn LangChain messages into one prompt for Codex."""
    if len(messages) == 1 and isinstance(messages[0], HumanMessage):
        return _text(messages[0].content)  # the common case: a single question

    parts = ["Here is the conversation so far. Write the assistant's next reply."]
    for m in messages:
        if isinstance(m, HumanMessage):
            parts.append(f"<user>\n{_text(m.content)}\n</user>")
        elif isinstance(m, AIMessage):
            if _text(m.content):
                parts.append(f"<assistant>\n{_text(m.content)}\n</assistant>")
            for call in m.tool_calls:
                args = json.dumps(call.get("args") or {}, ensure_ascii=False)
                parts.append(f'<tool_call id="{call.get("id")}" name="{call.get("name")}">{args}</tool_call>')
        elif isinstance(m, ToolMessage):
            name = f' name="{m.name}"' if m.name else ""
            failed = ' status="error"' if m.status == "error" else ""
            parts.append(f'<tool_result tool_call_id="{m.tool_call_id}"{name}{failed}>\n{_text(m.content)}\n</tool_result>')
        else:
            parts.append(f"<{m.type}>\n{_text(m.content)}\n</{m.type}>")
    return "\n\n".join(parts)


def _tools_prompt(specs: list[dict], choice: str | None) -> str:
    """Describe the bound tools and how to call them."""
    parts = [
        "You can call the tools below. The caller runs them and sends you the results.",
        json.dumps(specs, indent=2, ensure_ascii=False),
        'Reply with JSON. Put any text for the user in "content", and the tools to call in "tool_calls". '
        'For each call, give the tool name in "name" and its arguments in "args" as a JSON object encoded '
        'as a string, for example "{\\"city\\": \\"Paris\\"}". The arguments must match the tool\'s parameters. '
        'Use an empty "tool_calls" list when no tool is needed, and give your final answer in "content" '
        'once you have the results you need.',
    ]
    if choice == "any":
        parts.append("You must call at least one tool in this reply.")
    elif choice and choice != "auto":
        parts.append(f'You must call the "{choice}" tool in this reply.')
    return "\n\n".join(parts)


def _tool_choice(choice: Any) -> str | None:
    """LangChain's tool_choice forms, reduced to None, "auto", "any", "none" or a tool name."""
    if isinstance(choice, dict):  # {"type": "function", "function": {"name": ...}}, {"type": "tool", "name": ...}, {"type": "any"}
        choice = (choice.get("function") or {}).get("name") or choice.get("name") or choice.get("type")
    if choice is True or choice == "required":
        return "any"
    return choice if isinstance(choice, str) else None


def _tool_reply(data: dict) -> dict:
    """The model's reply when tools are bound: {"content": text, "tool_calls": [LangChain tool calls]}.

    Codex returns it as JSON matching the schema, parsed into "structured_output". If that's missing,
    the answer text is used as plain text with no tool calls.
    """
    reply = data.get("structured_output")
    if not isinstance(reply, dict):
        return {"content": data.get("result") or "", "tool_calls": []}

    calls = []
    for call in reply.get("tool_calls") or []:
        if not isinstance(call, dict) or not call.get("name"):
            continue  # skip anything that isn't a usable tool call
        args = call.get("args")
        if isinstance(args, str):  # the schema asks for the arguments as a JSON string
            try:
                args = json.loads(args) if args.strip() else {}
            except json.JSONDecodeError:
                args = None
        calls.append({
            "name": call["name"],
            "args": args if isinstance(args, dict) else {},
            "id": f"call_{uuid.uuid4().hex[:12]}",
            "type": "tool_call",
        })
    return {"content": str(reply.get("content") or ""), "tool_calls": calls}


def _cut_at_stop(text: str, stop: list[str] | None) -> str:
    """Cut the text at the first stop sequence, as LangChain expects."""
    for s in stop or []:
        if s and s in text:
            text = text[: text.index(s)]
    return text


def _metadata(model: str | None, called_tools: bool) -> dict:
    """LangChain's response_metadata, named as ChatOpenAI reports it.

    Codex's JSON output doesn't say which model answered, so model_name is the requested model
    (None when Codex's default was used).
    """
    return {"model_name": model, "finish_reason": "tool_calls" if called_tools else "stop"}


def _usage(data: dict) -> dict | None:
    """Token counts from Codex's result, in LangChain's format (LangSmith shows these).

    Codex reports them as OpenAI does: input_tokens already includes the cached tokens,
    and output_tokens already includes the reasoning tokens.
    """
    u = data.get("usage") or {}
    if not u:
        return None
    input_tokens = u.get("input_tokens") or 0
    output_tokens = u.get("output_tokens") or 0
    return {
        "input_tokens": input_tokens,
        "output_tokens": output_tokens,
        "total_tokens": input_tokens + output_tokens,
        "input_token_details": {"cache_read": u.get("cached_input_tokens") or 0},
        "output_token_details": {"reasoning": u.get("reasoning_output_tokens") or 0},
    }
