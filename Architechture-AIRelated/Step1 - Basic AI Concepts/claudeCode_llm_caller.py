"""
claudeCode_llm_caller - ask Claude questions from Python through Claude Code (no API key needed).

Each call runs Claude Code's non-interactive mode (`claude -p`), which uses the account you're
already logged into in Claude Code (the CLI or the VS Code extension).

    from claudeCode_llm_caller import ask_llm, ClaudeChat

    print(ask_llm("What is RAG?"))           # one-off question

    chat = ClaudeChat()                       # conversation that remembers earlier turns
    print(chat.ask("What is RAG?"))
    print(chat.ask("Give me a short example."))

For LangChain, LangGraph and LangSmith, use ChatClaudeCode from claudeCode_langchain.py.
See claudeCode_llm_caller.md for the full guide.
"""

from __future__ import annotations  # lets the "str | None" hints work on Python 3.9 (Apple's built-in python3)

import json
import os
import platform
import re
import shutil
import subprocess
import sys
from pathlib import Path

__all__ = [
    "ask_llm", "ClaudeChat", "run_claude", "answering_model", "ClaudeCodeError", "find_claude",
    "DEFAULT_SYSTEM_PROMPT", "DEFAULT_TIMEOUT",
]

DEFAULT_SYSTEM_PROMPT = "You are a helpful assistant. Answer clearly and concisely."
DEFAULT_TIMEOUT = 600  # seconds


class ClaudeCodeError(RuntimeError):
    """Claude Code couldn't be found or started, took too long, or returned an error."""


def find_claude() -> str | None:
    """Return the path of the Claude Code executable, or None if it can't be found.

    Looks at the CLAUDE_CLI environment variable, then PATH, then the usual install
    locations for Windows or macOS, then the newest copy bundled with the VS Code extension.
    """
    if os.environ.get("CLAUDE_CLI"):
        return os.environ["CLAUDE_CLI"]
    if shutil.which("claude"):
        return shutil.which("claude")

    home = Path.home()
    # Usual install locations, for when Python wasn't started from a shell that has them on PATH
    # (for example, a script launched from an IDE or from Finder on macOS).
    if os.name == "nt":
        exe_name = "claude.exe"
        known = [
            home / ".local" / "bin" / exe_name,                            # native installer
            Path(os.environ.get("APPDATA", home)) / "npm" / "claude.cmd",  # npm install -g
        ]
    else:
        exe_name = "claude"
        known = [
            home / ".local" / "bin" / exe_name,     # native installer
            Path("/opt/homebrew/bin/claude"),       # Homebrew on Apple silicon
            Path("/usr/local/bin/claude"),          # Homebrew on Intel Macs, npm install -g
            home / ".claude" / "local" / exe_name,  # older "local" installs
        ]
    for path in known:
        if path.is_file():
            return str(path)

    # The copy bundled with the Claude Code extension for VS Code, found the same way the extension finds it:
    # resources/native-binaries/<platform>-<arch>/ (multi-platform builds), then resources/native-binary/.
    machine = platform.machine().lower()
    arch = {"amd64": "x64", "x86_64": "x64", "aarch64": "arm64"}.get(machine, machine)
    found = []
    for ext_dir in home.glob(".vscode*/extensions/anthropic.claude-code-*"):
        version = re.search(r"claude-code-(\d+)\.(\d+)\.(\d+)", ext_dir.name)
        if not version:
            continue
        resources = ext_dir / "resources"
        for exe in (resources / "native-binaries" / f"{sys.platform}-{arch}" / exe_name,
                    resources / "native-binary" / exe_name):
            if exe.is_file():
                found.append((tuple(map(int, version.groups())), exe))
                break
    return str(max(found, key=lambda f: f[0])[1]) if found else None


def ask_llm(
    question: str,
    system_prompt: str | None = DEFAULT_SYSTEM_PROMPT,
    model: str | None = None,
    effort: str | None = None,
    timeout: float = DEFAULT_TIMEOUT,
) -> str:
    """Ask Claude one question and return the answer text.

    Nothing is remembered between calls, and the question isn't saved in Claude Code's
    history. Use ClaudeChat when you want follow-up questions.
    """
    data = run_claude(question, system_prompt=system_prompt, model=model, effort=effort, timeout=timeout)
    return data.get("result", "")


class ClaudeChat:
    """A conversation with Claude: each ask() sees the earlier questions and answers."""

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
        self.session_id: str | None = None  # Claude Code session ID, set after the first answer

    def ask(self, question: str) -> str:
        """Ask a question in this conversation and return the answer text."""
        data = run_claude(
            question,
            system_prompt=self.system_prompt,
            model=self.model,
            effort=self.effort,
            timeout=self.timeout,
            session_id=self.session_id,
            keep_session=True,
        )
        self.session_id = data.get("session_id")
        return data.get("result", "")


def run_claude(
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
    """Run `claude -p` once and return Claude Code's full JSON result as a dict.

    The answer text is in "result". With json_schema, Claude's reply must match that JSON Schema,
    and the parsed reply is in "structured_output". Also useful: "usage" (token counts) and
    "session_id" (with keep_session=True, pass it back as session_id to continue the conversation).
    ask_llm(), ClaudeChat and the LangChain adapter are all built on this.
    """
    claude = find_claude()
    if not claude:
        raise ClaudeCodeError(
            "Claude Code not found. Install it, or set CLAUDE_CLI to the full path of "
            "the claude program (claude.exe on Windows)."
        )

    cmd = [
        claude, "-p",
        "--output-format", "json",
        "--safe-mode",          # skip CLAUDE.md, memory, hooks and plugins, so answers don't depend on the folder
        "--tools", "",          # plain Q&A: no file, shell or web tools
        "--strict-mcp-config",  # and no MCP connectors
    ]
    if system_prompt:
        cmd += ["--system-prompt", system_prompt]
    if model:
        cmd += ["--model", model]
    if effort:
        cmd += ["--effort", effort]  # low | medium | high | xhigh | max
    if json_schema:
        cmd += ["--json-schema", json.dumps(json_schema)]
    if session_id:
        cmd += ["--resume", session_id]
    if not keep_session:
        cmd.append("--no-session-persistence")  # don't save one-off questions in Claude Code's history

    try:
        # The prompt goes in on stdin, so quotes, newlines or a leading "-" can't break the command line.
        proc = subprocess.run(
            cmd, input=prompt, capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=timeout
        )
    except subprocess.TimeoutExpired:
        raise ClaudeCodeError(f"Claude Code took longer than {timeout} seconds to answer.") from None
    except OSError as e:
        raise ClaudeCodeError(f"Could not start Claude Code ({claude}): {e}") from None

    try:
        data = json.loads(proc.stdout)
    except json.JSONDecodeError:
        raise ClaudeCodeError(
            proc.stderr.strip() or proc.stdout.strip() or f"Claude Code exited with code {proc.returncode}"
        ) from None
    if isinstance(data, list):  # with Claude Code's verbose setting on, it prints every message; the result is last
        data = next((d for d in reversed(data) if isinstance(d, dict) and d.get("type") == "result"), None)
    if not isinstance(data, dict):
        raise ClaudeCodeError(f"Claude Code returned no result (exit code {proc.returncode}).")
    if data.get("is_error"):
        raise ClaudeCodeError(data.get("result") or data.get("subtype") or "unknown error")
    return data


def answering_model(data: dict) -> str | None:
    """The model that wrote the answer in a run_claude() result, such as "claude-opus-5-5".

    Claude Code reports usage for every model it ran ("modelUsage"), including a small helper model it uses
    for housekeeping. The answering model is the one whose token counts match the run's main "usage".
    """
    usage = data.get("usage") or {}
    per_model = data.get("modelUsage") or {}
    main_counts = (usage.get("input_tokens"), usage.get("output_tokens"))
    for name, counts in per_model.items():
        if (counts.get("inputTokens"), counts.get("outputTokens")) == main_counts:
            return name
    return next(iter(per_model)) if len(per_model) == 1 else None
