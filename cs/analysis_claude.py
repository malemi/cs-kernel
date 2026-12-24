"""One Claude call on the operator's subscription, inside a closed environment.

The mail analysis hands this module text written by strangers, so the call is
built to be unable to act: `bubblewrap` with an empty HOME and only the
`claude` binary and the libraries it loads, no tool and no MCP server, and a
command line that holds nothing taken from a mail. The paid API is excluded by
the empty environment and checked on the start event of every call.

Claude Code opens a file named in the prompt as `@path`, with no tool allowed
too. Attachments are therefore switched off, and `prove_no_mentions` shows
before the first call of a run that the installed build opens nothing. The
login is no file in there: the access token alone goes in on a pipe, which
Claude empties.
"""

from __future__ import annotations

import json
import os
import shutil
import subprocess
import tempfile
import threading
import time
from dataclasses import dataclass, field
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

CALL_TIMEOUT = 240
MAX_OUTPUT_TOKENS = 8000
RENEW_MARGIN = 300  # seconds of token life under which the login is renewed

# Any of these in the job's own environment would let a call be billed to an API
# account or sent elsewhere. The jail clears its environment; the job refuses
# anyway, because a person who set one expects it to be used.
PAID_ENV = (
    "ANTHROPIC_API_KEY", "ANTHROPIC_AUTH_TOKEN", "ANTHROPIC_BASE_URL",
    "CLAUDE_CODE_USE_BEDROCK", "CLAUDE_CODE_USE_VERTEX", "CLAUDE_CODE_USE_FOUNDRY",
    "CLAUDE_CODE_OAUTH_TOKEN",
)
# No `@path` attachment, no telemetry.
JAIL_ENV = {
    "CLAUDE_CODE_DISABLE_ATTACHMENTS": "1",
    "CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC": "1",
}

_FLAGS = ("--tools", "", "--strict-mcp-config", "--setting-sources", "",
          "--no-session-persistence")
_PING = "Reply with the single word: ok"


class Failure(Exception):
    """A call that produced no answer; `code` is what the engine is told."""

    def __init__(self, code: str, detail: str = ""):
        super().__init__(f"{code}: {detail}" if detail else code)
        self.code = code
        self.detail = detail


@dataclass
class Reply:
    text: str
    seconds: float
    input_tokens: int = 0
    output_tokens: int = 0
    utilization: float | None = None
    events: list = field(default_factory=list)
    usage: dict = field(default_factory=dict)


def claude_binary() -> Path:
    found = os.environ.get("CLAUDE_BIN") or str(Path.home() / ".local/bin/claude")
    if not os.path.exists(found):
        found = shutil.which("claude") or found
    if not os.path.exists(found):
        raise Failure("error", "claude binary not found")
    return Path(found).resolve()


def credentials_path() -> Path:
    base = os.environ.get("CLAUDE_CONFIG_DIR") or str(Path.home() / ".claude")
    return Path(base) / ".credentials.json"


def read_login() -> dict:
    try:
        login = json.loads(credentials_path().read_text())["claudeAiOauth"]
        if not login["accessToken"] or not isinstance(login["expiresAt"], (int, float)):
            raise KeyError("accessToken")
        return login
    except (OSError, ValueError, KeyError, TypeError) as exc:
        # The exception text can quote the file; name only its kind.
        raise Failure("login", f"no subscription login ({type(exc).__name__})") from None


def seconds_left(login: dict, now: float | None = None) -> float:
    return login["expiresAt"] / 1000 - (time.time() if now is None else now)


def _clean_env() -> dict:
    return {"HOME": str(Path.home()), "TERM": "dumb",
            "PATH": "/usr/local/bin:/usr/bin:/bin",
            **({"CLAUDE_CONFIG_DIR": os.environ["CLAUDE_CONFIG_DIR"]}
               if os.environ.get("CLAUDE_CONFIG_DIR") else {})}


def renew_outside_jail(binary: Path) -> None:
    """A fixed-text call with the real login, so Claude renews its own token."""
    try:
        subprocess.run(
            [str(binary), "-p", "--model", "haiku", *_FLAGS],
            input=_PING, text=True, capture_output=True, timeout=CALL_TIMEOUT,
            env=_clean_env(), cwd="/", check=False,
        )
    except subprocess.TimeoutExpired:
        raise Failure("error", "login renewal did not finish") from None


def libraries(binary: Path) -> list[str]:
    """The files the dynamic loader maps for `binary`, as `ldd` lists them."""
    out = subprocess.run(["ldd", str(binary)], capture_output=True, text=True, check=True)
    paths = []
    for line in out.stdout.splitlines():
        for word in line.split():
            if word.startswith("/"):
                paths.append(word)
    return paths


def _memfile(data: bytes) -> int:
    fd = os.memfd_create("jail")
    os.write(fd, data)
    os.lseek(fd, 0, os.SEEK_SET)
    return fd


def _pipe(data: bytes) -> int:
    """The read end of a pipe holding `data` (far below the pipe's buffer)."""
    read, write = os.pipe()
    try:
        os.write(write, data)
    finally:
        os.close(write)
    return read


def jail_argv(binary: Path, libs: list[str], token_fd: int, system_fd: int,
              model: str, max_tokens: int, extra: tuple = ()) -> list[str]:
    argv = [
        "bwrap", "--unshare-all", "--share-net", "--die-with-parent", "--new-session",
        "--clearenv", "--proc", "/proc", "--dev", "/dev", "--tmpfs", "/tmp",
        "--tmpfs", "/h", "--tmpfs", "/w", "--chdir", "/w",
        "--ro-bind", "/etc/ssl/certs", "/etc/ssl/certs",
        "--setenv", "HOME", "/h", "--setenv", "TERM", "dumb",
        "--setenv", "CLAUDE_CODE_OAUTH_TOKEN_FILE_DESCRIPTOR", str(token_fd),
        "--setenv", "CLAUDE_CODE_MAX_OUTPUT_TOKENS", str(max_tokens),
    ]
    for key, value in JAIL_ENV.items():
        argv += ["--setenv", key, value]
    for name in ("/etc/resolv.conf", "/etc/hosts", "/etc/nsswitch.conf"):
        if os.path.exists(name):
            argv += ["--ro-bind", os.path.realpath(name), name]
    for lib in libs:
        argv += ["--ro-bind", os.path.realpath(lib), lib]
    argv += [
        "--ro-bind", str(binary), "/claude",
        "--ro-bind-data", str(system_fd), "/h/system.txt",
        *extra,
        "--", "/claude", "-p", "--output-format", "stream-json", "--verbose",
        "--model", model, "--system-prompt-file", "/h/system.txt", *_FLAGS,
    ]
    return argv


def prove_no_mentions(binary: Path, libs: list[str]) -> None:
    """Show that this build opens no file that the prompt names with `@`.

    One call in the jail against a server on this machine, with no login: files
    holding a marker are mounted, the prompt mentions them, and the request the
    server receives must not hold the marker. Nothing reaches the provider.
    """
    marker = "MENTION-" + os.urandom(8).hex()
    bodies: list[bytes] = []

    class Capture(BaseHTTPRequestHandler):
        def log_message(self, *args):
            pass

        def do_POST(self):
            body = self.rfile.read(int(self.headers.get("content-length") or 0))
            if self.path.startswith("/v1/messages"):
                bodies.append(body)
            reply = (b'{"type":"error","error":{"type":"invalid_request_error",'
                     b'"message":"local check"}}')
            self.send_response(400)
            self.send_header("content-type", "application/json")
            self.send_header("content-length", str(len(reply)))
            self.end_headers()
            self.wfile.write(reply)

        do_GET = do_POST

    with tempfile.TemporaryDirectory() as directory:
        # Ordinary files: Claude does not attach what `--ro-bind-data` makes.
        Path(directory, "file.txt").write_text(marker + "\n")
        Path(directory, marker + ".listed").write_text("")
        server = ThreadingHTTPServer(("127.0.0.1", 0), Capture)
        threading.Thread(target=server.serve_forever, daemon=True).start()
        fds = (_pipe(b"no-login"), _memfile(b"local check"))
        try:
            subprocess.run(
                jail_argv(binary, libs, *fds, "haiku", 64, extra=(
                    "--ro-bind", directory, "/w/check",
                    "--setenv", "ANTHROPIC_BASE_URL",
                    f"http://127.0.0.1:{server.server_port}")),
                input="@check/file.txt @/w/check/file.txt @check/", text=True,
                capture_output=True, timeout=60, pass_fds=fds, check=False,
                env={"PATH": "/usr/bin:/bin"},
            )
        except (OSError, subprocess.TimeoutExpired) as exc:
            raise Failure("error", f"mention check did not run ({type(exc).__name__})") from None
        finally:
            for fd in fds:
                os.close(fd)
            server.shutdown()
            server.server_close()
    if not bodies:
        raise Failure("error", "mention check: claude sent no request")
    if any(marker.encode() in body for body in bodies):
        raise Failure("isolation", "claude opened a file that the prompt mentions")


def read_events(stdout: str) -> list[dict]:
    events = []
    for line in stdout.splitlines():
        try:
            event = json.loads(line)
        except ValueError:
            continue
        if isinstance(event, dict):
            events.append(event)
    return events


def interpret(events: list[dict], seconds: float) -> Reply:
    """Turn the event stream of one call into a reply, or raise what stopped it."""
    start = next((e for e in events
                  if e.get("type") == "system" and e.get("subtype") == "init"), None)
    if start is None:
        raise Failure("error", "no start event")
    if start.get("tools") != [] or start.get("mcp_servers") != [] \
            or start.get("apiKeySource") != "none":
        raise Failure("isolation", "start event shows tools, a server or an API key")
    utilization = None
    for event in events:
        if event.get("type") != "rate_limit_event":
            continue
        info = event.get("rate_limit_info") or {}
        if info.get("isUsingOverage"):
            raise Failure("quota", "call would use paid extra usage")
        if info.get("status") == "rejected":
            raise Failure("quota", "usage limit reached")
        week = (info.get("unifiedWindows") or {}).get("seven_day") or {}
        if isinstance(week.get("utilization"), (int, float)):
            utilization = float(week["utilization"])
    result = next((e for e in events if e.get("type") == "result"), None)
    if result is None:
        raise Failure("error", "no result event")
    usage = result.get("usage") or {}
    reply = Reply(
        text=result.get("result") or "", seconds=seconds,
        input_tokens=sum(int(usage.get(k) or 0) for k in (
            "input_tokens", "cache_creation_input_tokens", "cache_read_input_tokens")),
        output_tokens=int(usage.get("output_tokens") or 0),
        utilization=utilization,
        usage={k: int(usage.get(k) or 0) for k in (
            "input_tokens", "output_tokens",
            "cache_creation_input_tokens", "cache_read_input_tokens")},
    )
    if not result.get("is_error") and result.get("subtype") == "success":
        return reply
    # Claude names the kind of a failed call on its assistant event.
    kinds = {e["error"] for e in events
             if e.get("type") == "assistant" and isinstance(e.get("error"), str)}
    status = result.get("api_error_status")
    if status == 429 or kinds & {"rate_limit", "billing_error"}:
        raise Failure("quota", "usage limit reached")
    if status in (401, 403) or kinds & {"authentication_failed", "oauth_org_not_allowed"}:
        raise Failure("login", "login refused")
    if kinds & {"max_output_tokens", "invalid_request"}:
        # The request itself is at fault: an empty answer counts as a wrong one.
        reply.text = ""
        return reply
    raise Failure("error", f"call failed (status {status}, {sorted(kinds)})")


class Claude:
    """The agent as the job sees it: `ready`, then `ask`."""

    def __init__(self, model: str = "sonnet"):
        self.model = model
        self.utilization: float | None = None
        self._libs: list[str] | None = None
        self._binary: Path | None = None
        self._renewed_for: float | None = None
        self._proven = False
        self._refused: Failure | None = None

    def binary(self) -> Path:
        if self._binary is None:
            self._binary = claude_binary()
        return self._binary

    def libs(self) -> list[str]:
        if self._libs is None:
            self._libs = libraries(self.binary())
        return self._libs

    def prove(self) -> None:
        """Once per run and build: no call with mail text before this passes."""
        if self._refused is not None:
            raise self._refused
        if not self._proven:
            try:
                prove_no_mentions(self.binary(), self.libs())
            except Failure as failure:
                self._refused = failure
                raise
            self._proven = True

    def ready(self) -> bool:
        """False while the login is about to expire and cannot yet be renewed.

        Also runs the mention check, so that its time is not an answer's time.

        The job then takes no request. A login that is missing or has expired is
        not "wait": the next call raises, so the engine learns why.
        """
        try:
            self.prove()
            login = read_login()
            if seconds_left(login) >= RENEW_MARGIN:
                return True
            expiry = login["expiresAt"]
            if seconds_left(login) > 0 and self._renewed_for == expiry:
                return False
            self._renewed_for = expiry
            renew_outside_jail(self.binary())
            login = read_login()
        except Failure:
            return True
        return login["expiresAt"] != expiry or seconds_left(login) <= 0

    def ask(self, system: str, prompt: str, max_tokens: int = MAX_OUTPUT_TOKENS,
            timeout: float = CALL_TIMEOUT) -> Reply:
        paid = [name for name in PAID_ENV if os.environ.get(name)]
        if paid:
            raise Failure("isolation", f"the job environment sets {', '.join(paid)}")
        login = read_login()
        if seconds_left(login) <= 0:
            raise Failure("login", "the login has expired")
        binary = self.binary()
        self.prove()
        fds = (_pipe(login["accessToken"].encode()), _memfile(system.encode()))
        began = time.monotonic()
        try:
            done = subprocess.run(
                jail_argv(binary, self.libs(), *fds, self.model,
                          max(1, min(int(max_tokens), MAX_OUTPUT_TOKENS))),
                input=prompt, text=True, capture_output=True, timeout=timeout,
                pass_fds=fds, check=False, env={"PATH": "/usr/bin:/bin"},
            )
        except subprocess.TimeoutExpired:
            raise Failure("timeout", f"no answer in {timeout:.0f}s") from None
        except OSError as exc:
            raise Failure("error", f"could not start the jail ({type(exc).__name__})") from None
        finally:
            for fd in fds:
                os.close(fd)
        events = read_events(done.stdout)
        if not events:
            raise Failure("error", f"claude exited {done.returncode} without output")
        reply = interpret(events, time.monotonic() - began)
        reply.events = events
        if reply.utilization is not None:
            self.utilization = reply.utilization
        return reply

    def check(self) -> Reply:
        """A fixed-text call: proves the jail and the login and reads the week."""
        return self.ask("Answer exactly as asked.", _PING, 64)
