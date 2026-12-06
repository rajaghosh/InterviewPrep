"""
claudeCode_langchain - use Claude Code as a LangChain chat model (no API key needed).

ChatClaudeCode works wherever LangChain expects a chat model: chains (prompt | llm | parser),
agents with tools (langchain.agents.create_agent), LangGraph graphs, and LangSmith tracing.

    from claudeCode_langchain import ChatClaudeCode

    llm = ChatClaudeCode()                    # or ChatClaudeCode(model="sonnet", effort="low")
    print(llm.invoke("What is RAG?").content)

Needs LangChain (Python 3.10+):  pip install langchain langgraph
See claudeCode_llm_caller.md for the full guide.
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

from claudeCode_llm_caller import DEFAULT_SYSTEM_PROMPT, DEFAULT_TIMEOUT, answering_model, run_claude

__all__ = ["ChatClaudeCode"]

# When tools are bound, Claude must reply in this shape (enforced by Claude Code's --json-schema option).
TOOL_REPLY_SCHEMA = {
    "type": "object",
    "properties": {
        "content": {"type": "string"},
        "tool_calls": {
            "type": "array",
            "items": {
                "type": "object",
                "properties": {"name": {"type": "string"}, "args": {"type": "object"}},
                "required": ["name", "args"],
            },
        },
    },
    "required": ["content", "tool_calls"],
}


class ChatClaudeCode(BaseChatModel):
    """LangChain chat model that answers through Claude Code.

    There are no temperature or top_k settings: current Claude models reject them and Claude Code
    has no option for them. Passing them raises an error rather than being silently ignored.
    """

    model_config = ConfigDict(extra="forbid")

    model: str | None = None
    """Model alias or name, e.g. "opus" or "sonnet". None uses your Claude Code default."""
    effort: str | None = None
    """How hard Claude thinks: "low", "medium", "high", "xhigh" or "max". None uses Claude Code's default."""
    timeout: float = DEFAULT_TIMEOUT
    """Seconds to wait for each answer."""

    @property
    def _llm_type(self) -> str:
        return "claude-code"

    @property
    def _identifying_params(self) -> dict[str, Any]:
        return {"model": self.model, "effort": self.effort}

    def bind_tools(self, tools: Sequence[Any], *, tool_choice: Any = None, **kwargs: Any):
        """Let Claude call these tools. Used by create_agent, LangGraph's ToolNode and with_structured_output."""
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
            data = run_claude(_tools_prompt(tools, choice) + "\n\n" + conversation,
                              json_schema=TOOL_REPLY_SCHEMA, **options)
            reply = _tool_reply(data)
            message = AIMessage(
                content=_cut_at_stop(reply["content"], stop),
                tool_calls=reply["tool_calls"],
                usage_metadata=_usage(data),
                response_metadata=_metadata(data, called_tools=bool(reply["tool_calls"])),
            )
        else:
            data = run_claude(conversation, **options)
            message = AIMessage(
                content=_cut_at_stop(data.get("result", ""), stop),
                usage_metadata=_usage(data),
                response_metadata=_metadata(data, called_tools=False),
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
    """Turn LangChain messages into one prompt for Claude Code."""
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


def _tools_prompt(tools: list[dict], choice: str | None) -> str:
    """Describe the bound tools and how to call them."""
    specs = [t.get("function", t) for t in tools]
    parts = [
        "You can call the tools below. The caller runs them and sends you the results.",
        json.dumps(specs, indent=2, ensure_ascii=False),
        'Reply with JSON. Put any text for the user in "content", and the tools to call, with arguments '
        'that match their parameters, in "tool_calls". Use an empty "tool_calls" list when no tool is '
        'needed, and give your final answer in "content" once you have the results you need.',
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
    """Claude's reply when tools are bound: {"content": text, "tool_calls": [LangChain tool calls]}.

    Claude Code normally returns it already parsed in "structured_output". If it doesn't, the answer
    text is parsed as JSON instead, and if that isn't JSON either, it's used as plain text.
    """
    reply = data.get("structured_output")
    if not isinstance(reply, dict):
        try:
            reply = json.loads(data.get("result") or "")
        except json.JSONDecodeError:
            reply = None
    if not isinstance(reply, dict):
        return {"content": data.get("result") or "", "tool_calls": []}

    calls = []
    for call in reply.get("tool_calls") or []:
        if not isinstance(call, dict) or not call.get("name"):
            continue  # skip anything that isn't a usable tool call
        args = call.get("args")
        if isinstance(args, str):  # arguments sent as a JSON string
            try:
                args = json.loads(args)
            except json.JSONDecodeError:
                args = None
        calls.append({
            "name": call["name"],
            "args": args if isinstance(args, dict) else {},
            "id": f"call_{uuid.uuid4().hex[:12]}",
            "type": "tool_call",
        })
    return {"content": _fix_double_escaping(str(reply.get("content") or "")), "tool_calls": calls}


def _fix_double_escaping(text: str) -> str:
    """Undo the second layer of escaping Claude sometimes adds to the reply text inside its JSON.

    It shows up as a literal backslash-n pair twice in a row ("\\n\\n") or as backslash-quote, in text
    with no real line breaks. Text without those signs is returned unchanged.
    """
    if "\n" in text or ("\\n\\n" not in text and '\\"' not in text):
        return text
    try:
        return json.loads(f'"{text}"')
    except json.JSONDecodeError:  # for example, the text also has a plain double quote in it
        return text.replace("\\n", "\n").replace('\\"', '"')


def _cut_at_stop(text: str, stop: list[str] | None) -> str:
    """Cut the text at the first stop sequence, as LangChain expects."""
    for s in stop or []:
        if s and s in text:
            text = text[: text.index(s)]
    return text


def _metadata(data: dict, called_tools: bool) -> dict:
    """LangChain's response_metadata: which model answered, and why it stopped (as ChatAnthropic reports them)."""
    reason = data.get("stop_reason")
    if called_tools:
        reason = "tool_use"
    elif reason == "tool_use":  # Claude Code's own step for the JSON reply, not a call to one of your tools
        reason = "end_turn"
    return {"model_name": answering_model(data), "stop_reason": reason}


def _usage(data: dict) -> dict | None:
    """Token counts from Claude Code's result, in LangChain's format (LangSmith shows these)."""
    u = data.get("usage") or {}
    if not u:
        return None
    cache_read = u.get("cache_read_input_tokens") or 0
    cache_write = u.get("cache_creation_input_tokens") or 0
    input_tokens = (u.get("input_tokens") or 0) + cache_read + cache_write
    output_tokens = u.get("output_tokens") or 0
    return {
        "input_tokens": input_tokens,
        "output_tokens": output_tokens,
        "total_tokens": input_tokens + output_tokens,
        "input_token_details": {"cache_read": cache_read, "cache_creation": cache_write},
    }
