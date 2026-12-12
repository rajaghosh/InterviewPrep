"""
Ask an LLM (Claude) from the command line - no API key needed.

Every call goes through Claude Code: claudeCode_llm_caller.py for plain Python, and
claudeCode_langchain.py (ChatClaudeCode) for LangChain and LangGraph.

Usage (use python3 instead of python on macOS):
    python test1.py                                       chat (type 'exit' to quit)
    python test1.py "What is RAG?"                        one question (the user prompt)
    python test1.py "What is RAG?" --system "You are terse." --model sonnet --effort low
    python test1.py --demo langchain "vector databases"   LangChain chain: prompt | llm | parser
    python test1.py --demo agent "Weather in Pune?"       LangChain agent that calls a tool
    python test1.py --demo langgraph "What is CAP?"       LangGraph graph: draft, then improve
    python test1.py --help                                all options

The demos need LangChain:  pip install langchain langgraph
LangSmith tracing: set LANGSMITH_TRACING=true and LANGSMITH_API_KEY=<your key>, then run as usual.
"""

import argparse
import sys

from claudeCode_llm_caller import ClaudeChat, ClaudeCodeError, ask_llm, find_claude

SYSTEM_PROMPT = (
    "You are a helpful assistant for software architecture and AI interview prep. "
    "Answer clearly and concisely, and include short code examples when they help."
)
EFFORT_LEVELS = ["low", "medium", "high", "xhigh", "max"]
NO_SAMPLING = (
    "temperature and top_k aren't available: current Claude models reject them, and Claude Code "
    "has no option for them. Use --effort to trade speed for thoroughness instead."
)


def parse_args() -> argparse.Namespace:
    p = argparse.ArgumentParser(description="Ask Claude through Claude Code (no API key needed).")
    p.add_argument("user_prompt", nargs="?", help="the question to ask (optional; leave it out to chat)")
    p.add_argument("--system", help="system prompt (optional; defaults to an interview-prep assistant)")
    p.add_argument("--model", help='model alias or name, e.g. "opus" or "sonnet" (default: your Claude Code model)')
    p.add_argument("--effort", choices=EFFORT_LEVELS, help="how hard Claude thinks (default: Claude Code's setting)")
    p.add_argument("--temperature", type=float, help="not available with Claude Code (explains why)")
    p.add_argument("--top-k", type=int, help="not available with Claude Code (explains why)")
    p.add_argument("--demo", choices=["langchain", "agent", "langgraph"], help="run a LangChain or LangGraph example")
    return p.parse_args()


def traced(fn, name: str):
    """Record each call in LangSmith when tracing is on. Unchanged if langsmith isn't installed."""
    try:
        from langsmith import traceable
    except ImportError:
        return fn
    return traceable(run_type="llm", name=name)(fn)


# ---------- Plain Python: claudeCode_llm_caller ----------

def ask_once(args: argparse.Namespace) -> None:
    ask = traced(ask_llm, "claude-code ask_llm")
    print(ask(args.user_prompt, system_prompt=args.system or SYSTEM_PROMPT, model=args.model, effort=args.effort))


def chat(args: argparse.Namespace) -> None:
    conversation = ClaudeChat(system_prompt=args.system or SYSTEM_PROMPT, model=args.model, effort=args.effort)
    ask = traced(conversation.ask, "claude-code chat")
    print("Chatting with Claude via Claude Code. Type 'exit' to quit.\n")
    while True:
        question = input("You: ").strip()
        if not question:
            continue
        if question.lower() in {"exit", "quit"}:
            break
        try:
            print(f"LLM: {ask(question)}\n")
        except ClaudeCodeError as e:  # keep the chat going: the next question may work
            print(f"Claude Code error: {e}\n(Ask again, or type 'exit' to quit.)\n")


# ---------- LangChain / LangGraph: claudeCode_langchain.ChatClaudeCode ----------

def demo_langchain(llm, topic: str, system: str) -> None:
    """LangChain chain: the same prompt | llm | parser pattern as with ChatOpenAI."""
    from langchain_core.output_parsers import StrOutputParser
    from langchain_core.prompts import ChatPromptTemplate

    prompt = ChatPromptTemplate.from_messages([
        ("system", system),
        ("user", "Explain {topic} in two short sentences."),
    ])
    chain = prompt | llm | StrOutputParser()
    print(chain.invoke({"topic": topic}))


def demo_agent(llm, question: str, system: str) -> None:
    """LangChain agent with a tool (create_agent runs on LangGraph)."""
    from langchain.agents import create_agent
    from langchain_core.tools import tool

    @tool
    def get_weather(city: str) -> str:
        """Get the current weather for a given city."""
        return f"It's always sunny and 72°F in {city}!"

    agent = create_agent(model=llm, tools=[get_weather], system_prompt=system)
    result = agent.invoke({"messages": [{"role": "user", "content": question}]})
    for message in result["messages"]:
        message.pretty_print()


def demo_langgraph(llm, question: str, system: str) -> None:
    """LangGraph graph with two steps: draft an answer, then review and improve it."""
    from langgraph.graph import END, START, MessagesState, StateGraph

    def draft(state: MessagesState):
        return {"messages": [llm.invoke([("system", system), *state["messages"]])]}

    def improve(state: MessagesState):
        review = "Check your answer for accuracy and clarity, then reply with only an improved version."
        return {"messages": [llm.invoke([("system", system), *state["messages"], ("user", review)])]}

    graph = StateGraph(MessagesState)
    graph.add_node("draft", draft)
    graph.add_node("improve", improve)
    graph.add_edge(START, "draft")
    graph.add_edge("draft", "improve")
    graph.add_edge("improve", END)
    result = graph.compile().invoke({"messages": [("user", question)]})
    print(f"Draft:\n{result['messages'][1].content}\n\nImproved:\n{result['messages'][-1].content}")


DEMOS = {
    # name: (function, default user prompt, default system prompt)
    "langchain": (demo_langchain, "vector databases", "You are a helpful assistant that explains concepts simply."),
    "agent": (demo_agent, "What's the weather in San Francisco?", "You are a helpful weather assistant."),
    "langgraph": (demo_langgraph, "What is the CAP theorem? Answer in two sentences.", SYSTEM_PROMPT),
}


def run_demo(args: argparse.Namespace) -> None:
    demo, default_prompt, default_system = DEMOS[args.demo]
    try:  # the demos import LangChain and LangGraph only when they run
        from claudeCode_langchain import ChatClaudeCode

        llm = ChatClaudeCode(model=args.model, effort=args.effort)
        demo(llm, args.user_prompt or default_prompt, args.system or default_system)
    except ImportError as e:
        print(f"This demo needs LangChain and LangGraph: pip install langchain langgraph  ({e})")
        sys.exit(1)


def main() -> None:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")  # no crash on Windows when output is redirected

    args = parse_args()
    if args.temperature is not None or args.top_k is not None:
        print(NO_SAMPLING)
        sys.exit(2)
    if not find_claude():
        print("Claude Code not found. Install it, or set CLAUDE_CLI to the full path of the claude program.")
        sys.exit(1)

    try:
        if args.demo:
            run_demo(args)
        elif args.user_prompt:
            ask_once(args)
        else:
            chat(args)
    except ClaudeCodeError as e:
        print(f"Claude Code error: {e}")
        sys.exit(1)
    except (KeyboardInterrupt, EOFError):
        print("\nBye!")


if __name__ == "__main__":
    main()
