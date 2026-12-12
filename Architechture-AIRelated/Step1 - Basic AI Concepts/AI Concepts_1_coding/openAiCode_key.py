"""
openAiCode_key - ask OpenAI models questions from Python through the Codex CLI (no API key needed).

Each call runs Codex's non-interactive mode (`codex exec`), which uses the account you're
already signed into in Codex (`codex login`, for example with your ChatGPT plan).
It is the Codex counterpart of claudeCode_key.py, with the same kind of functions:

    from openAiCode_key import ask_llm, CodexChat

    print(ask_llm("What is RAG?"))           # one-off question

    chat = CodexChat()                        # conversation that remembers earlier turns
    print(chat.ask("What is RAG?"))
    print(chat.ask("Give me a short example."))

Codex is a coding agent, so every call turns its agent tools off (shell, code execution, web search,
connectors, plugins, browser, computer use, image generation) and runs in an empty temporary folder
with a read-only sandbox. That makes each call plain question and answer, like claudeCode_key.py.
"""

from __future__ import annotations  # lets the "str | None" hints work on Python 3.9 (Apple's built-in python3)

import json
import os
import platform
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

__all__ = [
    "ask_llm", "CodexChat", "run_codex", "CodexError", "find_codex",
    "DEFAULT_SYSTEM_PROMPT", "DEFAULT_TIMEOUT",
]

DEFAULT_SYSTEM_PROMPT = "You are a helpful assistant. Answer clearly and concisely."
DEFAULT_TIMEOUT = 600  # seconds

# Codex agent features turned off for plain question and answer. Unknown names are ignored by Codex,
# so this list keeps working when a Codex update renames or removes a feature.
DISABLED_FEATURES = [
    "shell_tool", "unified_exec", "code_mode_host",              # running commands and code
    "apps", "plugins", "remote_plugin", "hooks",                  # connectors, plugins, hooks
    "browser_use", "browser_use_external", "in_app_browser", "computer_use",
    "image_generation", "view_image",
    "goals", "tool_suggest", "sleep_tool", "multi_agent",
    "workspace_dependencies", "skill_mcp_dependency_install",
]

# Codex's Rust target name for each platform, as used in its npm package folders.
_TARGETS = {
    ("win32", "x64"): "x86_64-pc-windows-msvc",
    ("win32", "arm64"): "aarch64-pc-windows-msvc",
    ("darwin", "x64"): "x86_64-apple-darwin",
    ("darwin", "arm64"): "aarch64-apple-darwin",
    ("linux", "x64"): "x86_64-unknown-linux-musl",
    ("linux", "arm64"): "aarch64-unknown-linux-musl",
}


class CodexError(RuntimeError):
    """Codex couldn't be found or started, took too long, or returned an error."""


def find_codex() -> str | None:
    """Return the path of the Codex executable, or None if it can't be found.

    Looks at the CODEX_CLI environment variable, then the native codex.exe inside an npm install
    (Windows), then PATH, then the usual install locations for Windows or macOS.

    On Windows, npm installs Codex as codex.cmd, which runs through cmd.exe. The real codex.exe
    inside the npm package is used instead, so nothing goes through cmd.exe.
    """
    if os.environ.get("CODEX_CLI"):
        return os.environ["CODEX_CLI"]

    on_path = shutil.which("codex")
    home = Path.home()
    if os.name == "nt":
        npm_dirs = [Path(os.environ.get("APPDATA", home)) / "npm"]
        if on_path and Path(on_path).suffix.lower() in (".cmd", ".bat", ".ps1"):
            npm_dirs.insert(0, Path(on_path).parent)
        for npm_dir in npm_dirs:
            exe = _native_codex_in_npm(npm_dir / "node_modules")
            if exe:
                return exe

    if on_path:
        return on_path

    # Usual install locations, for when Python wasn't started from a shell that has them on PATH
    # (for example, a script launched from an IDE or from Finder on macOS).
    if os.name == "nt":
        known = [home / ".local" / "bin" / "codex.exe"]
    else:
        known = [
            home / ".local" / "bin" / "codex",
            Path("/opt/homebrew/bin/codex"),        # Homebrew on Apple silicon
            Path("/usr/local/bin/codex"),           # Homebrew on Intel Macs, npm install -g
        ]
    for path in known:
        if path.is_file():
            return str(path)
    return None


def _native_codex_in_npm(node_modules: Path) -> str | None:
    """The native codex binary inside an npm install of @openai/codex, found the way Codex's own launcher finds it."""
    machine = platform.machine().lower()
    arch = {"amd64": "x64", "x86_64": "x64", "aarch64": "arm64"}.get(machine, machine)
    plat = "win32" if os.name == "nt" else sys.platform
    target = _TARGETS.get((plat, arch))
    if not target:
        return None
    exe_name = "codex.exe" if os.name == "nt" else "codex"
    platform_package = f"codex-{plat}-{arch}"
    for vendor in (
        node_modules / "@openai" / "codex" / "node_modules" / "@openai" / platform_package / "vendor",
        node_modules / "@openai" / platform_package / "vendor",
        node_modules / "@openai" / "codex" / "vendor",
    ):
        exe = vendor / target / "bin" / exe_name
        if exe.is_file():
            return str(exe)
    return None


def ask_llm(
    question: str,
    system_prompt: str | None = DEFAULT_SYSTEM_PROMPT,
    model: str | None = None,
    effort: str | None = None,
    timeout: float = DEFAULT_TIMEOUT,
) -> str:
    """Ask Codex one question and return the answer text.

    Nothing is remembered between calls, and the question isn't saved in Codex's
    history. Use CodexChat when you want follow-up questions.
    """
    data = run_codex(question, system_prompt=system_prompt, model=model, effort=effort, timeout=timeout)
    return data.get("result", "")


class CodexChat:
    """A conversation with Codex: each ask() sees the earlier questions and answers."""

    def __init__(
        self,
        system_prompt: str | None = DEFAULT_SYSTEM_PROMPT,
        model: str | None = None,
        effort: str | None = None,
        timeout: float = DEFAULT_TIMEOUT,
    ):
        self.system_prompt = system_prompt
        self.model = model
        self.effort = effort
        self.timeout = timeout
        self.session_id: str | None = None  # Codex session (thread) ID, set after the first answer

    def ask(self, question: str) -> str:
        """Ask a question in this conversation and return the answer text."""
        data = run_codex(
            question,
            system_prompt=self.system_prompt,
            model=self.model,
            effort=self.effort,
            timeout=self.timeout,
            session_id=self.session_id,
            keep_session=True,
        )
        self.session_id = data.get("session_id") or self.session_id
        return data.get("result", "")


def run_codex(
    prompt: str,
    *,
    system_prompt: str | None = DEFAULT_SYSTEM_PROMPT,
    model: str | None = None,
    effort: str | None = None,
    json_schema: dict | None = None,
    session_id: str | None = None,
    keep_session: bool = False,
    timeout: float = DEFAULT_TIMEOUT,
) -> dict:
    """Run `codex exec` once and return the result as a dict.

    Keys, named like claudeCode_key.run_claude()'s result:
      "result"             the answer text (Codex's last message)
      "session_id"         with keep_session=True, pass it back as session_id to continue the conversation
      "usage"              token counts: input_tokens, cached_input_tokens, output_tokens, reasoning_output_tokens
      "structured_output"  with json_schema, the answer parsed as JSON (None if it couldn't be parsed)
      "warnings"           non-fatal notices from Codex
      "events"             every event Codex printed, for debugging

    model: an OpenAI model name Codex accepts. None uses Codex's default.
    effort: "none", "minimal", "low", "medium", "high", "xhigh" or "max". None uses the model's default.
    json_schema: the reply must match this JSON Schema. OpenAI uses strict mode, so every object's
      properties must all be listed in "required". "additionalProperties": false is added for you.
    """
    codex = find_codex()
    if not codex:
        raise CodexError(
            "Codex not found. Install it (npm install -g @openai/codex) and sign in (codex login), "
            "or set CODEX_CLI to the full path of the codex program (codex.exe on Windows)."
        )

    # An empty temporary folder is the working folder: Codex sees no project files, AGENTS.md or git repo.
    # It also holds the system prompt and schema files, so no free text goes on the command line.
    workdir = tempfile.mkdtemp(prefix="openAiCode_key_")
    try:
        cmd = [codex, "exec"]
        if session_id:
            cmd.append("resume")  # `codex exec resume` takes the same options as a new session, except --sandbox and -C
        cmd += [
            "--json",                    # one JSON event per line on stdout
            "--skip-git-repo-check",     # the temporary folder isn't a git repo
            "--ignore-user-config",      # skip ~/.codex/config.toml (MCP servers, profiles), so answers don't depend on it
            "--ignore-rules",            # and its command rules
            "-c", 'approval_policy="never"',
            "-c", 'sandbox_mode="read-only"',
            "-c", 'web_search="disabled"',
            "-c", "project_doc_max_bytes=0",  # don't read AGENTS.md files
        ]
        for feature in DISABLED_FEATURES:
            cmd += ["-c", f"features.{feature}=false"]
        if system_prompt:
            # Replaces Codex's built-in coding-agent instructions, like Claude Code's --system-prompt.
            instructions = Path(workdir) / "instructions.md"
            instructions.write_text(system_prompt, encoding="utf-8")
            cmd += ["-c", f"model_instructions_file={json.dumps(str(instructions))}"]
        if model:
            cmd += ["-m", model]
        if effort:
            cmd += ["-c", f"model_reasoning_effort={json.dumps(effort)}"]
        if json_schema:
            schema_file = Path(workdir) / "schema.json"
            schema_file.write_text(json.dumps(_strict_schema(json_schema)), encoding="utf-8")
            cmd += ["--output-schema", str(schema_file)]
        if not keep_session:
            cmd.append("--ephemeral")  # don't save one-off questions in Codex's history
        if session_id:
            cmd.append(session_id)
        cmd.append("-")  # read the prompt from stdin

        try:
            # The prompt goes in on stdin, so quotes, newlines or a leading "-" can't break the command line.
            proc = subprocess.run(
                cmd, input=prompt, capture_output=True, text=True, encoding="utf-8", errors="replace",
                timeout=timeout, cwd=workdir,
            )
        except subprocess.TimeoutExpired:
            raise CodexError(f"Codex took longer than {timeout} seconds to answer.") from None
        except OSError as e:
            raise CodexError(f"Could not start Codex ({codex}): {e}") from None
    finally:
        shutil.rmtree(workdir, ignore_errors=True)

    return _parse_events(proc, json_schema is not None)


def _parse_events(proc: subprocess.CompletedProcess, want_json: bool) -> dict:
    """Turn the JSON events Codex printed into run_codex()'s result dict, or raise CodexError."""
    events, messages, warnings, errors = [], [], [], []
    data: dict = {"session_id": None, "usage": None}
    failure = None
    for line in proc.stdout.splitlines():
        try:
            event = json.loads(line)
        except json.JSONDecodeError:
            continue  # not an event
        if not isinstance(event, dict):
            continue
        events.append(event)
        kind = event.get("type")
        if kind == "thread.started":
            data["session_id"] = event.get("thread_id")
        elif kind == "item.completed":
            item = event.get("item") or {}
            if item.get("type") == "agent_message":
                messages.append(item.get("text") or "")
            elif item.get("type") == "error":
                warnings.append(item.get("message") or "")
        elif kind == "turn.completed":
            data["usage"] = event.get("usage")
        elif kind == "turn.failed":
            failure = (event.get("error") or {}).get("message") or "the turn failed"
        elif kind == "error":
            errors.append(event.get("message") or "")

    if failure or (proc.returncode != 0 and not messages):
        message = failure or (errors[-1] if errors else "") or proc.stderr.strip() or f"Codex exited with code {proc.returncode}"
        raise CodexError(_readable_error(message))
    if not messages:
        raise CodexError(f"Codex returned no answer (exit code {proc.returncode}).")

    data["result"] = messages[-1]  # Codex's final message is the answer
    if want_json:
        try:
            data["structured_output"] = json.loads(data["result"])
        except json.JSONDecodeError:
            data["structured_output"] = None
    data["warnings"] = [w for w in warnings if w]
    data["events"] = events
    return data


def _readable_error(message: str) -> str:
    """Codex passes some API errors through as a JSON string; pull out the human-readable part."""
    try:
        parsed = json.loads(message)
    except (json.JSONDecodeError, TypeError):
        return message
    if isinstance(parsed, dict):
        inner = parsed.get("error")
        if isinstance(inner, dict) and inner.get("message"):
            return inner["message"]
        if parsed.get("message"):
            return parsed["message"]
    return message


def _strict_schema(schema):
    """A copy of a JSON Schema with "additionalProperties": false on every object, as OpenAI's strict mode requires."""
    if not isinstance(schema, dict):
        return schema
    out = dict(schema)
    for key in ("properties", "$defs", "definitions"):      # maps of name -> schema
        if isinstance(out.get(key), dict):
            out[key] = {name: _strict_schema(s) for name, s in out[key].items()}
    for key in ("items", "not"):                            # a single schema
        if isinstance(out.get(key), dict):
            out[key] = _strict_schema(out[key])
    for key in ("anyOf", "oneOf", "allOf", "prefixItems"):  # lists of schemas
        if isinstance(out.get(key), list):
            out[key] = [_strict_schema(s) for s in out[key]]
    kind = out.get("type")
    is_object = kind == "object" or (isinstance(kind, list) and "object" in kind) or "properties" in out
    if is_object and "additionalProperties" not in out:
        out["additionalProperties"] = False
    return out
