"""
LangChain examples that use Claude through claudeCode_llm_caller - no API key needed.

The same as test2.py, but with the model, effort and temperature settings written out explicitly
(see "Settings" below). test2.md explains every value they can take.

Two ways to connect LangChain to claudeCode_llm_caller:
  1. Wrap ask_llm() in a RunnableLambda. The simplest way, and enough for chains like prompt | llm | parser.
  2. Use ChatClaudeCode (claudeCode_langchain.py), a full LangChain chat model built on claudeCode_llm_caller.
     Needed for agents with tools, and for keeping who-said-what in conversations.

Usage (use python3 instead of python on macOS; needs: pip install langchain langgraph):
    python test2_a.py                                  run all three examples
    python test2_a.py chain "Kubernetes"               1. chain whose LLM step calls ask_llm() directly
    python test2_a.py chat-model "Kafka"               2. the same chain with ChatClaudeCode
    python test2_a.py agent "What's the weather in Pune?"   3. agent that calls a tool

LangSmith tracing: set LANGSMITH_TRACING=true and LANGSMITH_API_KEY=<your key>, then run as usual.
"""

import argparse
import sys

from langchain.agents import create_agent
from langchain_core.messages import HumanMessage
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompt_values import PromptValue
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.runnables import RunnableLambda
from langchain_core.tools import tool

from claudeCode_langchain import ChatClaudeCode  # way 2: a chat model built on claudeCode_llm_caller
from claudeCode_llm_caller import DEFAULT_SYSTEM_PROMPT, ClaudeCodeError, ask_llm  # way 1

# ---------- Settings for every example, written out explicitly (test2.md explains every value) ----------

# MODEL: which Claude model answers.
#   Full names:  "claude-opus-5-5" (Claude Opus 5.5), "claude-sonnet-5-5" (Claude Sonnet 5.5),
#                "claude-haiku-5-5" (Claude Haiku 5.5), "claude-fable-5-2" (Claude Fable 5.2)
#   Short names: "opus", "sonnet", "haiku", "fable" (each means the newest model in that family)
MODEL = "claude-opus-5-5"

# EFFORT: how hard Claude thinks before answering: "low", "medium", "high", "xhigh" or "max".
#   Higher is more careful but slower. "low" suits these short explanations and the simple agent.
EFFORT = "low"

# TEMPERATURE: not available. Current Claude models reject temperature (and top_k and top_p),
#   and Claude Code has no option for it. Keep it None: any other value stops the script with an explanation.
TEMPERATURE = None

# The prompt from the LangChain example: a system prompt, and a user prompt with a {topic} slot.
prompt = ChatPromptTemplate.from_messages([
    ("system", "You are a helpful assistant that explains concepts simply."),
    ("user", "Explain {topic} in two short sentences."),
])
parser = StrOutputParser()


# ---------- Way 1: call ask_llm() directly from a chain ----------

def call_claude(prompt_input: PromptValue | str) -> str:
    """Send a LangChain prompt to Claude with claudeCode_llm_caller.ask_llm().

    System messages become the system prompt, and the other messages become the user prompt.
    """
    messages = [HumanMessage(prompt_input)] if isinstance(prompt_input, str) else prompt_input.to_messages()
    system = "\n\n".join(m.text for m in messages if m.type == "system")
    user = "\n\n".join(m.text for m in messages if m.type != "system")
    return ask_llm(user, system_prompt=system or DEFAULT_SYSTEM_PROMPT, model=MODEL, effort=EFFORT)


def example_chain(topic: str) -> None:
    llm = RunnableLambda(call_claude, name="claude-code")  # instead of ChatOpenAI(model="gpt-4o-mini")
    chain = prompt | llm | parser
    print(chain.invoke({"topic": topic}))


# ---------- Way 2: ChatClaudeCode, a full LangChain chat model ----------

def example_chat_model(topic: str) -> None:
    llm = ChatClaudeCode(model=MODEL, effort=EFFORT)  # same chain, a real chat model in place of the lambda
    chain = prompt | llm | parser
    print(chain.invoke({"topic": topic}))


def example_agent(question: str) -> None:
    # Agents need a chat model that supports tools, so this uses ChatClaudeCode.
    @tool
    def get_weather(city: str) -> str:
        """Get the current weather for a given city."""
        return f"It's always sunny and 72°F in {city}!"

    agent = create_agent(
        model=ChatClaudeCode(model=MODEL, effort=EFFORT),  # instead of "claude-sonnet-4-6", which needs an API key
        tools=[get_weather],
        system_prompt="You are a helpful weather assistant.",
    )
    result = agent.invoke({"messages": [{"role": "user", "content": question}]})
    for message in result["messages"]:
        message.pretty_print()


EXAMPLES = {
    # name: (function, title, default topic or question)
    "chain": (example_chain, "chain whose LLM step calls ask_llm() directly", "vector databases"),
    "chat-model": (example_chat_model, "the same chain with ChatClaudeCode", "message queues"),
    "agent": (example_agent, "agent that calls a tool", "What's the weather in San Francisco?"),
}


def main() -> None:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")  # no crash on Windows when output is redirected

    p = argparse.ArgumentParser(description="LangChain examples that use Claude through claudeCode_llm_caller.")
    p.add_argument("example", nargs="?", choices=[*EXAMPLES, "all"], default="all",
                   help="which example to run (default: all)")
    p.add_argument("text", nargs="?", help="the topic or question for the example (optional)")
    args = p.parse_args()

    if TEMPERATURE is not None:
        print(f"TEMPERATURE = {TEMPERATURE!r} can't be used: current Claude models reject temperature, and Claude Code "
              "has no option for it. Set TEMPERATURE = None, and steer answers with EFFORT or the prompt (see test2.md).")
        sys.exit(2)
    print(f"Settings: model={MODEL}, effort={EFFORT}, temperature=not available (see test2.md)")

    names = list(EXAMPLES) if args.example == "all" else [args.example]
    try:
        for name in names:
            run, title, default_text = EXAMPLES[name]
            print(f"\n===== {name}: {title} =====\n")
            run(args.text or default_text)
    except ClaudeCodeError as e:
        print(f"Claude Code error: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
