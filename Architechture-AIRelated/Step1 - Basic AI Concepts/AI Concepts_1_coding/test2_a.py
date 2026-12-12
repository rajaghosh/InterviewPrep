r"""
LangChain examples that call Claude through Claude Code, with no API key.

The same examples and structure as test2_b.py, but using ChatClaudeCode (claudeCode_langchain.py, built on
claudeCode_llm_caller) instead of ChatAnthropic. Every request goes through Claude Code and uses your
Claude Code login, so it counts toward your Claude plan's usage rather than being billed to an API key.

Claude Code must be installed and signed in (the VS Code extension is enough). If it isn't found automatically:
    Windows (PowerShell):  $env:CLAUDE_CLI = "C:\path\to\claude.exe"
    macOS:                 export CLAUDE_CLI=/path/to/claude

Usage (use python3 instead of python on macOS; needs: pip install langchain langgraph):
    python test2_a.py                                       run all three examples
    python test2_a.py chain "Kubernetes"                    1. chain: prompt | ChatClaudeCode | parser
    python test2_a.py invoke "What is RAG?"                 2. one direct call, with token usage
    python test2_a.py agent "What's the weather in Pune?"   3. agent that calls a tool

LangSmith tracing: set LANGSMITH_TRACING=true and LANGSMITH_API_KEY=<your LangSmith key>, then run as usual.
"""

import argparse
import json
import sys

from langchain.agents import create_agent
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.tools import tool

from claudeCode_langchain import ChatClaudeCode
from claudeCode_llm_caller import ClaudeCodeError, find_claude

# ---------- Claude Code (in place of an API key) ----------
# The Claude Code program that answers, found automatically. It uses your Claude Code login.
CLAUDE_CODE = find_claude()

# ---------- Settings for every example (test2.md explains every value) ----------

# MODEL: which Claude model answers.
#   "claude-opus-5-5" (Claude Opus 5.5), "claude-sonnet-5-5" (Claude Sonnet 5.5),
#   "claude-haiku-5-5" (Claude Haiku 5.5) or "claude-fable-5-2" (Claude Fable 5.2).
#   Claude Code also takes the short names "opus", "sonnet", "haiku" and "fable".
MODEL = "claude-opus-5-5"

# EFFORT: how hard Claude thinks before answering: "low", "medium", "high", "xhigh" or "max".
#   Sent as Claude Code's --effort option.
EFFORT = "low"

# TEMPERATURE: not available. Current Claude models reject temperature (and top_k and top_p),
#   and Claude Code has no option for it. Keep it None; any other value stops the script.
TEMPERATURE = None

# MAX_TOKENS: not available. Claude Code can't cut an answer off at a length: its output limit turns an
#   over-long answer into an error. Ask for the length you want in the prompt instead.


def make_llm() -> ChatClaudeCode:
    """ChatClaudeCode with this file's settings."""
    return ChatClaudeCode(model=MODEL, effort=EFFORT)


# The prompt from the LangChain example: a system prompt, and a user prompt with a {topic} slot.
prompt = ChatPromptTemplate.from_messages([
    ("system", "You are a helpful assistant that explains concepts simply."),
    ("user", "Explain {topic} in two short sentences."),
])


def example_chain(topic: str) -> None:
    chain = prompt | make_llm() | StrOutputParser()  # instead of ChatOpenAI(model="gpt-4o-mini")
    print(chain.invoke({"topic": topic}))


def example_invoke(question: str) -> None:
    response = make_llm().invoke([
        ("system", "You are a helpful assistant for software architecture interview prep. Be concise."),
        ("user", question),
    ])
    if response.response_metadata.get("stop_reason") == "refusal":
        print("Claude declined to answer this question.")
        return
    print(response.text)
    usage = response.usage_metadata or {}
    model = response.response_metadata.get("model_name") or response.response_metadata.get("model")
    print(f"\n[model: {model} | input tokens: {usage.get('input_tokens')} | output tokens: {usage.get('output_tokens')}]")


def example_agent(question: str) -> None:
    @tool
    def get_weather(city: str) -> str:
        """Get the current weather for a given city."""
        return f"It's always sunny and 72°F in {city}!"

    agent = create_agent(
        model=make_llm(),  # a model name string here would need an API key, so pass the model itself
        tools=[get_weather],
        system_prompt="You are a helpful weather assistant.",
    )
    result = agent.invoke({"messages": [{"role": "user", "content": question}]})
    # A readable transcript, printed the same way as in test2_b.py.
    for message in result["messages"]:
        if message.type == "human":
            print(f"User:   {message.text}")
        elif message.type == "tool":
            print(f"Tool:   {message.name} returned: {message.text}")
        elif message.type == "ai":
            if message.text:
                print(f"Claude: {message.text}")
            for call in message.tool_calls:
                print(f"Claude: calls {call['name']}({json.dumps(call['args'], ensure_ascii=False)})")


EXAMPLES = {
    # name: (function, title, default topic or question)
    "chain": (example_chain, "chain: prompt | ChatClaudeCode | parser", "vector databases"),
    "invoke": (example_invoke, "one direct call, with token usage", "What is the CAP theorem?"),
    "agent": (example_agent, "agent that calls a tool", "What's the weather in San Francisco?"),
}


def main() -> None:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")  # no crash on Windows when output is redirected

    p = argparse.ArgumentParser(description="LangChain examples that call Claude through Claude Code.")
    p.add_argument("example", nargs="?", choices=[*EXAMPLES, "all"], default="all",
                   help="which example to run (default: all)")
    p.add_argument("text", nargs="?", help="the topic or question for the example (optional)")
    args = p.parse_args()

    if TEMPERATURE is not None:
        print(f"TEMPERATURE = {TEMPERATURE!r} can't be used: current Claude models reject temperature, and Claude Code "
              "has no option for it. Set TEMPERATURE = None, and steer answers with EFFORT or the prompt.")
        sys.exit(2)
    if not CLAUDE_CODE:
        print("Claude Code not found. Install it (the VS Code extension is enough) and sign in, or point to it:\n"
              '  Windows (PowerShell):  $env:CLAUDE_CLI = "C:\\path\\to\\claude.exe"\n'
              "  macOS:                 export CLAUDE_CLI=/path/to/claude")
        sys.exit(1)
    print(f"Settings: model={MODEL}, effort={EFFORT}, temperature=not available, Claude Code={CLAUDE_CODE}")

    names = list(EXAMPLES) if args.example == "all" else [args.example]
    try:
        for name in names:
            run, title, default_text = EXAMPLES[name]
            print(f"\n===== {name}: {title} =====\n")
            run(args.text or default_text)
    except ClaudeCodeError as e:  # Claude Code not signed in, a usage limit, a timeout, and so on
        print(f"Claude Code error: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
