# claudeCode_llm_caller

Ask Claude questions from your own Python scripts, using the Claude Code login you already have. No API key needed.

Two modules, used together or separately:

- **`claudeCode_llm_caller.py`** sends each question to Claude Code's non-interactive mode (`claude -p`) and returns Claude's answer. Standard library only.
- **`claudeCode_langchain.py`** wraps it as `ChatClaudeCode`, a LangChain chat model, for chains, agents with tools, LangGraph and LangSmith.

Two working examples are in this folder: [test1.py](test1.py), a command-line app, and [test2.py](test2.py), which shows LangChain calling claudeCode_llm_caller.

## Requirements

- **Python 3.9 or later** for `claudeCode_llm_caller.py`. On macOS, Apple's built-in `python3` (3.9) is fine.
- **Claude Code, signed in**, on Windows or macOS. The VS Code extension is enough: if you can chat with Claude in VS Code, the module can use it.
- **For LangChain and LangGraph:** Python 3.10 or later, and `pip install langchain langgraph`. The LangSmith client comes with LangChain.

## Quick start

Keep the modules in the same folder as your script (or add that folder to `PYTHONPATH`), then:

```python
from claudeCode_llm_caller import ask_llm

answer = ask_llm("What is the CAP theorem? Answer in 2 sentences.")
print(answer)
```

Expect a few seconds per question: Claude Code starts up for every call.

## Options

Every way of calling Claude takes the same options:

| Option | Default | What it does |
|---|---|---|
| user prompt | required | The question itself: the first argument of `ask_llm()` and `chat.ask()`. Any length; quotes and line breaks are fine. |
| `system_prompt` | `"You are a helpful assistant. Answer clearly and concisely."` | Instructions that shape every answer: role, tone, length, format. Pass `None` to use Claude Code's own built-in prompt. |
| `model` | `None` | `None` uses your Claude Code default model. Otherwise an alias such as `"opus"` or `"sonnet"`, or a full model name. |
| `effort` | `None` | How hard Claude thinks before answering: `"low"`, `"medium"`, `"high"`, `"xhigh"` or `"max"`. Lower is faster and uses less of your plan; higher is more thorough. `None` uses Claude Code's setting. |
| `timeout` | `600` | Seconds to wait for an answer before giving up. |

### Why there's no temperature or top_k

`temperature` and `top_k` control how randomly a model picks each next word. Current Claude models don't accept them (the API returns an error when they're sent), and Claude Code has no option to set them. So these modules don't offer them, and they say so instead of silently ignoring them:

- `test1.py --temperature 0.2` (or `--top-k 5`) prints this explanation and stops.
- `ChatClaudeCode(temperature=0)` raises a validation error.

To steer answers, use `effort` for thoroughness and the system prompt for style, length and format.

## One-off questions: `ask_llm()`

```python
ask_llm(question, system_prompt=DEFAULT_SYSTEM_PROMPT, model=None, effort=None, timeout=600) -> str
```

Returns the answer text. Each call stands alone: Claude doesn't see your earlier questions, and nothing is saved in Claude Code's history.

```python
from claudeCode_llm_caller import ask_llm

review = ask_llm(
    "Review this design: one Postgres instance behind three API servers.",
    system_prompt="You are a senior software architect. List the top 3 risks.",
    model="sonnet",
    effort="high",
)
print(review)
```

## Conversations: `ClaudeChat`

Use `ClaudeChat` when follow-up questions need the earlier ones.

```python
from claudeCode_llm_caller import ClaudeChat

chat = ClaudeChat(effort="low")
print(chat.ask("What is a vector database? Answer in one sentence."))
print(chat.ask("Name one popular example."))  # Claude knows "example" means a vector database
```

- `ClaudeChat(system_prompt=..., model=..., effort=..., timeout=...)` applies the options to every question in the conversation.
- `chat.ask(question)` returns the answer text.
- `chat.session_id` is the Claude Code session ID. It stays `None` until the first answer arrives.

Each `ClaudeChat` is saved as one session in Claude Code's history. That's what lets later questions see earlier ones.

## Full results: `run_claude()`

`ask_llm()`, `ClaudeChat` and `ChatClaudeCode` are all built on `run_claude()`. It returns Claude Code's whole JSON result as a dict, for when you need more than the answer text:

- `"result"`: the answer text.
- `"structured_output"`: with `json_schema=`, Claude's reply must match that JSON Schema, and this holds it already parsed.
- `"usage"`: token counts. `answering_model(data)` tells you which model wrote the answer, such as `"claude-opus-5-5"` (Claude Code also runs a small helper model, so `"modelUsage"` lists more than one).
- `"session_id"`: with `keep_session=True`, pass it back as `session_id=` to continue the conversation.

```python
from claudeCode_llm_caller import run_claude

data = run_claude(
    "Rate this interview answer from 1 to 5: 'TCP is connectionless.'",
    json_schema={
        "type": "object",
        "properties": {"score": {"type": "integer"}, "reason": {"type": "string"}},
        "required": ["score", "reason"],
    },
)
print(data["structured_output"])         # a dict like {"score": 1, "reason": "..."}
print(data["usage"]["output_tokens"])
```

## LangChain, LangGraph and LangSmith

`ChatClaudeCode` from `claudeCode_langchain.py` works anywhere LangChain expects a chat model. It takes `model`, `effort` and `timeout` (the same meanings as above). System messages become the system prompt. Each reply carries the same fields as LangChain's `ChatAnthropic`: token counts in `usage_metadata`, and `model_name` and `stop_reason` in `response_metadata`. [test2_a.py](test2_a.py) and [test2_b.py](test2_b.py) run the same examples on each, for comparison.

### Without ChatClaudeCode: wrap `ask_llm()`

A simple chain doesn't need `ChatClaudeCode`. You can wrap `ask_llm()` in a `RunnableLambda`, as [test2.py](test2.py) does:

```python
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.runnables import RunnableLambda
from claudeCode_llm_caller import DEFAULT_SYSTEM_PROMPT, ask_llm

def call_claude(prompt_value):
    messages = prompt_value.to_messages()
    system = "\n\n".join(m.text for m in messages if m.type == "system")
    user = "\n\n".join(m.text for m in messages if m.type != "system")
    return ask_llm(user, system_prompt=system or DEFAULT_SYSTEM_PROMPT)

prompt = ChatPromptTemplate.from_messages([
    ("system", "You are a helpful assistant that explains concepts simply."),
    ("user", "Explain {topic} in two short sentences."),
])
chain = prompt | RunnableLambda(call_claude) | StrOutputParser()
print(chain.invoke({"topic": "vector databases"}))
```

That's enough for a prompt with one user message. Use `ChatClaudeCode` instead for agents with tools, for conversations (it keeps track of who said what), and for token counts in LangSmith.

### Chains

Swap `ChatClaudeCode()` in where you'd use `ChatOpenAI(...)`; the rest of the chain doesn't change:

```python
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate
from claudeCode_langchain import ChatClaudeCode

prompt = ChatPromptTemplate.from_messages([
    ("system", "You are a helpful assistant that explains concepts simply."),
    ("user", "Explain {topic} in two short sentences."),
])
model = ChatClaudeCode()          # instead of ChatOpenAI(model="gpt-4o-mini")
parser = StrOutputParser()

chain = prompt | model | parser
print(chain.invoke({"topic": "vector databases"}))
```

### Agents with tools

Pass a `ChatClaudeCode` as the agent's model. A model name string such as `"claude-sonnet-4-6"` would need an Anthropic API key.

```python
from langchain.agents import create_agent
from langchain_core.tools import tool
from claudeCode_langchain import ChatClaudeCode

@tool
def get_weather(city: str) -> str:
    """Get the current weather for a given city."""
    return f"It's always sunny and 72°F in {city}!"

agent = create_agent(
    model=ChatClaudeCode(),
    tools=[get_weather],
    system_prompt="You are a helpful weather assistant.",
)
result = agent.invoke({"messages": [{"role": "user", "content": "What's the weather in San Francisco?"}]})
print(result["messages"][-1].content)
```

Claude decides when to call `get_weather`, LangChain runs it, and Claude answers using the result. Each model step is one Claude Code run, so this example takes two.

### Structured output

```python
from pydantic import BaseModel
from claudeCode_langchain import ChatClaudeCode

class Concept(BaseModel):
    name: str
    one_line_definition: str

concept = ChatClaudeCode().with_structured_output(Concept).invoke("Define idempotency.")
print(concept.one_line_definition)
```

### LangGraph

Call the model from any node. (Agents made with `create_agent` are LangGraph graphs too.)

```python
from langgraph.graph import END, START, MessagesState, StateGraph
from claudeCode_langchain import ChatClaudeCode

llm = ChatClaudeCode()

def answer(state: MessagesState):
    return {"messages": [llm.invoke(state["messages"])]}

graph = StateGraph(MessagesState)
graph.add_node("answer", answer)
graph.add_edge(START, "answer")
graph.add_edge("answer", END)
app = graph.compile()

result = app.invoke({"messages": [("user", "What is LangGraph?")]})
print(result["messages"][-1].content)
```

`demo_langgraph` in [test1.py](test1.py) is a two-step version: draft an answer, then review and improve it.

### LangSmith tracing

Turn tracing on with environment variables. Every LangChain and LangGraph run is then recorded, including each `ChatClaudeCode` call with its token counts:

```powershell
# Windows (PowerShell)
$env:LANGSMITH_TRACING = "true"
$env:LANGSMITH_API_KEY = "<your LangSmith key>"
$env:LANGSMITH_PROJECT = "interview-prep"   # optional
```

```bash
# macOS
export LANGSMITH_TRACING=true
export LANGSMITH_API_KEY=<your LangSmith key>
export LANGSMITH_PROJECT=interview-prep   # optional
```

To trace plain calls that don't go through LangChain, wrap them with `traceable` (test1.py already does this):

```python
from langsmith import traceable
from claudeCode_llm_caller import ask_llm

ask = traceable(run_type="llm", name="claude-code")(ask_llm)
print(ask("What is RAG?"))
```

A LangSmith key is separate from Claude; you get one from LangSmith (smith.langchain.com). Tracing sends your prompts and answers to LangSmith.

### How tool calling works

Claude Code can't call your Python functions itself. So when tools are bound, `ChatClaudeCode`:

1. Describes the tools in the prompt.
2. Requires Claude to reply in a fixed JSON shape (`content` plus a `tool_calls` list), using Claude Code's `--json-schema` option.
3. Returns that reply as a normal LangChain `AIMessage` with `tool_calls`.

LangChain then runs the tools and sends the results back on the next call, the same as with any other chat model.

## Handling errors

Every failure raises `ClaudeCodeError`, so one `except` covers them all:

```python
from claudeCode_llm_caller import ClaudeCodeError, ask_llm

try:
    print(ask_llm("Explain the ReAct agent pattern."))
except ClaudeCodeError as e:
    print(f"Couldn't get an answer: {e}")
```

| Message starts with | What to do |
|---|---|
| `Claude Code not found` | Install Claude Code (the VS Code extension or the CLI), or set `CLAUDE_CLI` to the full path of `claude` (`claude.exe` on Windows). See [Windows and macOS](#windows-and-macos). |
| `Could not start Claude Code (...)` | `CLAUDE_CLI` points to a file that doesn't exist or can't run. Fix the path or remove the variable. |
| `Claude Code took longer than ... seconds` | Pass a larger `timeout`, or ask for a shorter answer. |
| Mentions an unknown option | Your Claude Code is older than this module expects. Update it with `claude update`, or update the VS Code extension. |
| Anything else | Claude Code's own message, for example about signing in or a usage limit. Sign in through Claude Code, or wait for the limit to reset. |

`ChatClaudeCode` raises the same `ClaudeCodeError`. Its one extra error is a validation error when you pass a setting it doesn't have, such as `temperature`.

## Which Claude Code it runs

`find_claude()` returns the path of the Claude Code program the module will run, or `None` if there isn't one. It checks, in order:

1. The `CLAUDE_CLI` environment variable.
2. `claude` on your `PATH`.
3. The usual install locations for your operating system (listed below). This helps when Python is started without your shell's `PATH`, for example from an IDE, or from Finder on macOS.
4. The newest copy bundled with the Claude Code extension in your VS Code extensions folder, found the same way the extension itself finds it.

```python
from claudeCode_llm_caller import find_claude

print(find_claude())
```

## Windows and macOS

The modules behave the same on both. What differs is how you run Python, how you set `CLAUDE_CLI`, and where Claude Code is usually installed:

| | Windows | macOS |
|---|---|---|
| Run a script | `python test1.py` | `python3 test1.py` |
| Set `CLAUDE_CLI` for the current terminal | PowerShell: `$env:CLAUDE_CLI = "C:\path\to\claude.exe"` | `export CLAUDE_CLI=/path/to/claude` |
| Install locations it checks | `~\.local\bin\claude.exe` (native installer)<br>`%APPDATA%\npm\claude.cmd` (npm) | `~/.local/bin/claude` (native installer)<br>`/opt/homebrew/bin/claude` and `/usr/local/bin/claude` (Homebrew or npm)<br>`~/.claude/local/claude` (older installs) |
| VS Code extension copy | Under `~\.vscode\extensions\anthropic.claude-code-<version>…\resources\` | Under `~/.vscode/extensions/anthropic.claude-code-<version>…/resources/` |

LangChain needs Python 3.10 or later, so on a Mac whose only Python is Apple's 3.9, install a newer Python (for example from python.org or Homebrew) before using `ChatClaudeCode`.

## Example: test1.py

[test1.py](test1.py) is a command-line app built on both modules.

| Option | What it does |
|---|---|
| `"user prompt"` | The question (optional). Leave it out to start a chat. |
| `--system "..."` | System prompt (optional). Defaults to an interview-prep assistant. |
| `--model NAME` | Model alias or name, such as `sonnet` (optional). |
| `--effort LEVEL` | `low`, `medium`, `high`, `xhigh` or `max` (optional). |
| `--temperature`, `--top-k` | Not available: prints why and stops. |
| `--demo langchain` | LangChain chain: `prompt \| llm \| parser`. |
| `--demo agent` | LangChain agent that calls a `get_weather` tool. |
| `--demo langgraph` | LangGraph graph: draft an answer, then improve it. |

```text
python test1.py                                              # chat; type exit to quit
python test1.py "What is RAG?"                               # one question
python test1.py "What is RAG?" --system "You are terse." --effort low
python test1.py --demo langchain "vector databases"
python test1.py --demo agent "What's the weather in Pune?"
python test1.py --demo langgraph "What is the CAP theorem?"
```

On macOS, use `python3` instead of `python`. With the LangSmith variables set, every run is traced.

## Example: test2.py

[test2.py](test2.py) runs the LangChain examples on Claude Code and shows both ways of connecting LangChain to claudeCode_llm_caller:

| Command | What it runs |
|---|---|
| `python test2.py` | All three examples |
| `python test2.py chain "Kubernetes"` | A chain whose LLM step calls `ask_llm()` directly |
| `python test2.py chat-model "Kafka"` | The same chain with `ChatClaudeCode` |
| `python test2.py agent "What's the weather in Pune?"` | An agent that calls a `get_weather` tool |

`MODEL` and `EFFORT` at the top of the file apply to every example, and [test2.md](test2.md) explains every value they can take. On macOS, use `python3` instead of `python`.

## How it works

For each call, the module runs:

```text
claude -p --output-format json --safe-mode --tools "" --strict-mcp-config --system-prompt "<system prompt>"
```

- The prompt goes in on standard input, so nothing in it can break the command line.
- `--safe-mode` switches off Claude Code's customizations: `CLAUDE.md` files, memory, hooks and plugins. So a question gets the same treatment whichever folder you run it from.
- `--tools ""` and `--strict-mcp-config` turn off Claude Code's own tools and connectors. Claude only answers: it doesn't read files, run commands or search the web.
- `--model`, `--effort` and `--json-schema` are added when you set those options.
- Claude Code prints a JSON result. `ask_llm()` returns its `result` field; `run_claude()` returns the whole thing. Any error raises `ClaudeCodeError`.
- `ask_llm()` adds `--no-session-persistence`, so nothing is saved. `ClaudeChat` keeps the `session_id` from the first answer and adds `--resume <session_id>` to each later question.
- `ChatClaudeCode` turns LangChain's message list into one prompt (earlier turns and tool results included), since each Claude Code run starts fresh.

## Limitations

- **Slower than calling the API.** Starting Claude Code adds a few seconds to every call, including every step of a LangChain agent.
- **No streaming.** The whole answer arrives at once; LangChain's `.stream()` returns it as a single chunk.
- **Text only.** Images in LangChain messages are skipped.
- **No temperature or top_k.** See [Why there's no temperature or top_k](#why-theres-no-temperature-or-top_k).
- **No answer-length limit.** Claude Code's `CLAUDE_CODE_MAX_OUTPUT_TOKENS` setting doesn't cut an answer short: it turns an over-long answer into an error, after retrying. So there's no `max_tokens` option. Ask for the length you want in the prompt.
- **Claude Code's tools and customizations are off.** Answers come from the model's own knowledge, and `CLAUDE.md` files, memory, hooks and plugins don't apply. Your LangChain tools still work, as described above.
- **Uses the signed-in account.** Calls count toward the usage of the Claude account signed in to Claude Code, the same as chatting in Claude Code.
- **Runs as whoever runs the script.** Each person needs their own Claude Code sign-in. For an app or service that other people use, call the Claude API with an API key instead.
- **npm installs on Windows.** If Claude Code was installed with npm (`claude.cmd`), Windows' command shell can mangle double quotes in system prompts and in the tool descriptions used for tool calling. The native installer and the VS Code extension aren't affected.
