"""
LangChain examples that call Claude through the Anthropic API, with an API key.

The same examples as test2.py, but using LangChain's official Anthropic integration (ChatAnthropic, from
langchain-anthropic) instead of Claude Code. Every request goes to the Anthropic API and is billed to the
Claude Console account that owns the key, separately from any Claude.ai or Claude Code subscription.

The API key is read from the ANTHROPIC_API_KEY environment variable. Never write the key into this file.
    Windows (PowerShell):  $env:ANTHROPIC_API_KEY = "<your key>"
    macOS:                 export ANTHROPIC_API_KEY=<your key>

Usage (use python3 instead of python on macOS; needs: pip install langchain langchain-anthropic):
    python test2_b.py                                       run all three examples
    python test2_b.py chain "Kubernetes"                    1. chain: prompt | ChatAnthropic | parser
    python test2_b.py invoke "What is RAG?"                 2. one direct call, with token usage
    python test2_b.py agent "What's the weather in Pune?"   3. agent that calls a tool

LangSmith tracing: set LANGSMITH_TRACING=true and LANGSMITH_API_KEY=<your LangSmith key>, then run as usual.
"""

import argparse
import json
import os
import sys

import anthropic
from langchain.agents import create_agent
from langchain_anthropic import ChatAnthropic
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.tools import tool

# ---------- API key ----------
# Read from the environment, so the key never appears in the code (or in git).
API_KEY = os.environ.get("ANTHROPIC_API_KEY")

# ---------- Settings for every example (test2.md explains every value) ----------

# MODEL: which Claude model answers.
#   "claude-opus-5-5" (Claude Opus 5.5), "claude-sonnet-5-5" (Claude Sonnet 5.5),
#   "claude-haiku-5-5" (Claude Haiku 5.5) or "claude-fable-5-2" (Claude Fable 5.2)
MODEL = "claude-opus-5-5"

# EFFORT: how hard Claude thinks before answering: "low", "medium", "high", "xhigh" or "max".
#   Sent as the API's output_config.effort. Claude Opus 5.5 uses "medium" when none is sent.
EFFORT = "low"

# TEMPERATURE: not available. Current Claude models reject temperature (and top_k and top_p): the API
#   returns an error. Keep it None so ChatAnthropic never sends one; any other value stops the script.
TEMPERATURE = None

# MAX_TOKENS: the longest answer allowed, in tokens.
MAX_TOKENS = 16000


def make_llm() -> ChatAnthropic:
    """ChatAnthropic with this file's API key and settings."""
    return ChatAnthropic(
        model=MODEL,
        api_key=API_KEY,
        max_tokens=MAX_TOKENS,
        effort=EFFORT,
        # If Claude declines a request on safety grounds, the API reruns it on a fallback model it picks.
        betas=["server-side-fallback-2026-07-01"],
        model_kwargs={"fallbacks": "default"},
    )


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
        model=make_llm(),  # with an API key, model="claude-opus-5-5" also works here
        tools=[get_weather],
        system_prompt="You are a helpful weather assistant.",
    )
    result = agent.invoke({"messages": [{"role": "user", "content": question}]})
    # A readable transcript. (pretty_print() would show ChatAnthropic's raw content blocks, thinking included.)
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


def api_error_text(e: anthropic.APIStatusError) -> str:
    """The API's own error message, without the status code and raw JSON around it."""
    body = e.body if isinstance(e.body, dict) else {}
    return (body.get("error") or {}).get("message") or e.message


EXAMPLES = {
    # name: (function, title, default topic or question)
    "chain": (example_chain, "chain: prompt | ChatAnthropic | parser", "vector databases"),
    "invoke": (example_invoke, "one direct call, with token usage", "What is the CAP theorem?"),
    "agent": (example_agent, "agent that calls a tool", "What's the weather in San Francisco?"),
}


def main() -> None:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")  # no crash on Windows when output is redirected

    p = argparse.ArgumentParser(description="LangChain examples that call Claude through the Anthropic API.")
    p.add_argument("example", nargs="?", choices=[*EXAMPLES, "all"], default="all",
                   help="which example to run (default: all)")
    p.add_argument("text", nargs="?", help="the topic or question for the example (optional)")
    args = p.parse_args()

    if TEMPERATURE is not None:
        print(f"TEMPERATURE = {TEMPERATURE!r} can't be used: current Claude models reject temperature, so the "
              "API would return an error. Set TEMPERATURE = None, and steer answers with EFFORT or the prompt.")
        sys.exit(2)
    if not API_KEY:
        print("No Anthropic API key found. Create one in the Claude Console (API Keys), then set it:\n"
              '  Windows (PowerShell):  $env:ANTHROPIC_API_KEY = "<your key>"\n'
              "  macOS:                 export ANTHROPIC_API_KEY=<your key>")
        sys.exit(1)
    print(f"Settings: model={MODEL}, effort={EFFORT}, temperature=not available, API key=from ANTHROPIC_API_KEY")

    names = list(EXAMPLES) if args.example == "all" else [args.example]
    try:
        for name in names:
            run, title, default_text = EXAMPLES[name]
            print(f"\n===== {name}: {title} =====\n")
            run(args.text or default_text)
    except anthropic.AuthenticationError:
        print("The API key was rejected. Check ANTHROPIC_API_KEY.")
    except anthropic.PermissionDeniedError as e:
        print(f"This API key isn't allowed to do that: {api_error_text(e)}")
    except anthropic.NotFoundError as e:
        print(f"Not found. Check that MODEL is a valid model name: {api_error_text(e)}")
    except anthropic.RateLimitError:
        print("Rate limited: too many requests. Wait a little and try again.")
    except anthropic.BadRequestError as e:  # for example, a credit balance that's too low
        print(f"The API rejected the request: {api_error_text(e)}")
    except anthropic.APIStatusError as e:
        print(f"API error ({e.status_code}): {api_error_text(e)}")
    except anthropic.APIConnectionError:
        print("Couldn't reach the Anthropic API. Check your internet connection.")
    else:
        return
    sys.exit(1)


if __name__ == "__main__":
    main()
