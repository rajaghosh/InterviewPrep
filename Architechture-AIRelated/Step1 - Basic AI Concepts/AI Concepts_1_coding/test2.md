# test2.py settings: model, effort and temperature

Two settings at the top of [test2.py](test2.py) apply to all three examples (`chain`, `chat-model` and `agent`):

```python
MODEL = None   # which Claude model answers
EFFORT = None  # how hard it thinks before answering
```

Change a value, save, and run `python test2.py` again (`python3` on macOS). Temperature has no setting, for the reasons [below](#temperature-top_k-and-top_p).

[test2_a.py](test2_a.py) has the same structure, examples (`chain`, `invoke`, `agent`) and settings as test2_b.py below, but runs on Claude Code through `ChatClaudeCode`, so it needs no API key. Its settings are written out: `MODEL = "claude-opus-5-5"`, `EFFORT = "low"` and `TEMPERATURE = None`. Setting `TEMPERATURE` to a number makes it stop and explain why that can't work. `MAX_TOKENS` is listed but not available: Claude Code can't cut an answer off at a length, because its output limit turns an over-long answer into an error.

[test2_b.py](test2_b.py) runs similar examples through the Anthropic API instead of Claude Code, using LangChain's `ChatAnthropic` (`pip install langchain-anthropic`). Some differences:

- It needs an API key in the `ANTHROPIC_API_KEY` environment variable, never in the code.
- Calls are billed to the Claude Console account that owns the key.
- Its settings work the same way. `MODEL` takes the full model names, `EFFORT` is sent as the API's `output_config.effort`, and `TEMPERATURE` must stay `None` because the API itself rejects it on current Claude models.

## MODEL

| Value | Runs | Good for |
|---|---|---|
| `None` (current) | Your Claude Code default: Claude Opus 5.5 on this PC | Everyday use |
| `"opus"` | Claude Opus 5.5 (`claude-opus-5-5`) | A strong all-rounder |
| `"sonnet"` | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | Faster everyday answers, and lighter on your plan |
| `"haiku"` | Claude Haiku 5.5 (`claude-haiku-5-5`) | Quick, simple questions. The fastest and lightest |
| `"fable"` | Claude Fable 5.2 (`claude-fable-5-2`) | The hardest reasoning. The slowest, and the heaviest on your plan |

- These were checked on this PC on 2026-11-15. Each alias always means the latest model in its family, so it can change when Claude Code updates. A full name such as `"claude-sonnet-5-5"` also works, and always runs that exact model.
- Which models you can use depends on your Claude plan. Fable is available on this one.
- In the background, Claude Code also uses Claude Haiku 5.5 for small housekeeping tasks. The answer itself always comes from the model you chose.

## EFFORT

Effort sets how much Claude thinks before it answers. More thinking gives more careful answers, but takes longer and uses more of your plan.

| Value | What it does | Use it for |
|---|---|---|
| `None` (current) | Uses the effort level set in Claude Code | Everyday use |
| `"low"` | Least thinking; the fastest | Definitions, quick facts, simple chat |
| `"medium"` | Some thinking | Most everyday questions |
| `"high"` | More thinking | Design reviews, tricky reasoning, anything you'll rely on |
| `"xhigh"` | A lot of thinking | Complex coding and multi-step agent work |
| `"max"` | The most thinking; the slowest | The hardest problems, where getting it right matters more than time |

Effort isn't a length setting. To get a short or long answer, say so in the prompt, as test2.py's prompt does with "in two short sentences".

## Temperature, top_k and top_p

**None of these are available here.** Current Claude models don't accept them: the Claude API returns an error if a request includes them. Claude Code has no option for them either. So in this folder:

- test2.py has no `TEMPERATURE` setting.
- `ask_llm()` and `ClaudeChat` have no `temperature` parameter.
- `ChatClaudeCode(temperature=0.2)` raises a validation error instead of silently ignoring the value.
- `python test1.py --temperature 0.2` (or `--top-k 5`) prints why and stops.

### What the values mean

Useful background for interviews, since many other models still have these settings. All three control how the model picks each next word (token) from the ones it considers likely:

| Setting | Values | Lower | Higher |
|---|---|---|---|
| `temperature` | Older Claude models took `0.0` to `1.0` (default `1.0`); OpenAI models take `0` to `2` | More focused and repeatable answers | More varied, creative answers |
| `top_k` | A whole number, such as `40` | Picks from only the few most likely next words | Considers more candidate words |
| `top_p` | `0.0` to `1.0` | Picks from only the smallest set of words whose chances add up to `p` | Allows a wider choice of words |

### What to use instead

| You want | Use |
|---|---|
| More careful answers | A higher `EFFORT` |
| Faster answers | A lower `EFFORT`, or `MODEL = "haiku"` or `"sonnet"` |
| A certain style, length or tone | Say it in the system prompt or the user prompt |
| More creative or varied answers | Ask for it in the prompt, for example "give three different approaches" |
| The same format every time | Structured output: `json_schema=` in `run_claude()`, or `with_structured_output()` in LangChain |

## The same settings elsewhere

| Setting | test2.py | test1.py | Python code |
|---|---|---|---|
| Model | `MODEL = "sonnet"` | `--model sonnet` | `ask_llm(..., model="sonnet")` or `ChatClaudeCode(model="sonnet")` |
| Effort | `EFFORT = "low"` | `--effort low` | `ask_llm(..., effort="low")` or `ChatClaudeCode(effort="low")` |
| Temperature | Not available | `--temperature` explains why | Not available |

[claudeCode_llm_caller.md](claudeCode_llm_caller.md) has the full guide to the modules.
