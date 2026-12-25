"""manifest.toml — the COMPLETE declared per-company variance, loaded here.

The manifest is the ONLY place a company value (mailbox, brand, slug,
scope, adapter choice, campaign carve-out…) may live: the kernel package
carries none (charter + CI grep gate). `cs.config.load()` finds it at the
stamped-repo root (`./manifest.toml`, overridable via `$CS_MANIFEST` for
sandboxed tests), validates it, and feeds it to `Settings` as the
lowest-priority value layer:

    process env  >  repo .env  >  ~/.<slug>-cs/.env  >  platform env file
                 >  manifest.toml  >  kernel defaults

Hard exclusions (kernel invariants, deliberately NOT manifest fields):
the send boundary, the cron deny-list, the Gmail-Sent dedup ground truth,
engine RPC shapes, the module path `cs` (`prog_name` is display-only),
the reserved standing-instructions project slug and its one writer
(`cs instructions` / `instructions.store`), and secret VALUES (the
manifest names required env KEYS only).

Template-only tables ([repo], [cron]) are tolerated and ignored at
runtime — they are consumed by the stamping template, not by the kernel.
[skills] and [extensions] were stamped until v0.18.0 and are still
tolerated so an existing clone needs no edit, but nothing reads them and
the template no longer emits them.
"""
from __future__ import annotations

import os
import tomllib
from pathlib import Path
from typing import Literal, Optional
from uuid import UUID
import re

from pydantic import BaseModel, ConfigDict, Field, ValidationError, field_validator, model_validator


class ManifestError(RuntimeError):
    """manifest.toml is missing-but-required, unparsable, or invalid.
    Raised LOUD at config load — never at the first dossier."""


class _Table(BaseModel):
    model_config = ConfigDict(extra="ignore")


class Company(_Table):
    name: str = ""
    display_name: str = ""
    from_name: str = ""          # From: display-name on fixed-template bulk
    slug: str = ""               # derives ~/.<slug>-cs and every state path
    prog_name: str = ""          # argparse prog — DISPLAY ONLY (module path stays `cs`)


class Operator(_Table):
    email_address: str = ""      # also derives SELF cc + dedup identity prints
    imap_host: str = "imap.gmail.com"
    imap_port: int = 993
    smtp_host: str = "smtp.gmail.com"
    smtp_port: int = 587
    # Other mailboxes of THIS company whose Sent / All Mail the contact-history
    # fan-out also reads (`cs/mailboxes.py`). ADDRESSES ONLY — the credentials
    # live in the clone's own env file, never in this repo or any other. Same
    # mail domain as `email_address`, enforced loudly at config load
    # (`cs/config.parse_read_mailboxes`), for the reason `CS_ACCOUNTS` carries
    # the same rule: this list decides whose mail a shared machine opens.
    read_mailboxes: list[str] = []


class FounderSweep(_Table):
    enabled: bool = False
    account: str = ""


class Engine(_Table):
    owner_uid: str = ""          # daemon gates token.sub == this
    ws_url: str = ""             # e.g. wss://<engine-host>; client appends /ws/<uid>
    sa_path: str = ""            # service-account key; default derives from slug
    # names + default; REAL uids live in the env layer (CS_ACCOUNTS)
    accounts: dict[str, str] = {}
    founder_sweep: FounderSweep = FounderSweep()


class CrmShopify(_Table):
    api_version: str = "2025-10"
    env_prefix: str = ""         # env keys <PREFIX>_STORE_DOMAIN/_CLIENT_ID/_SECRET
                                 # (+ optional <PREFIX>_ADMIN_TOKEN); bare SHOPIFY_* fallback


class Crm(_Table):
    adapter: str = "none"        # validated against cs.crm registry at config load
    shopify: Optional[CrmShopify] = None


class ProducerMrcallTracking(_Table):
    script_path: str = ""
    python_path: str = ""


class Producer(_Table):
    adapter: str = "none"        # validated against cs.ingest registry at config load
    mrcall_tracking: Optional[ProducerMrcallTracking] = None


class Campaigns(_Table):
    # Comma-separated campaign names a dedicated process owns; "" = none. A
    # single bare name is the one-element case, so clones written before the
    # list existed need no edit. Matching is exact per name, never by prefix.
    excluded_campaign: str = ""


WORKSET_DEFAULT = 4
WORKSET_MAX = 8


class Knobs(_Table):
    operator_workset_limit: int = Field(WORKSET_DEFAULT, strict=True, ge=1, le=WORKSET_MAX)
    dedup_days: int = 30
    cron_fallback_model: str = ""
    cron_fallback_budget_usd: float = 0.0
    cs_triage_mode: str = "draft"   # draft | send — bounded by the send-boundary invariant
    timezone: str = "Europe/Rome"
    sms_hour: int = 18
    reminder_max: int = 3
    system_senders: str = ""        # comma-separated no-reply/system addresses the
                                    # `unanswered` sweep ignores (env CS_SYSTEM_SENDERS wins)
    colleague_addresses: str = ""  # exact comma-separated colleague senders
    # cs/send_guard.py — the only two per-company knobs of the model-output
    # send guard. The banned list EXTENDS the kernel's (it never replaces it:
    # the kernel phrases out the writer as an AI, which no company wants sent).
    send_guard_min_chars: int = 40
    send_guard_banned_phrases: str = ""   # comma-separated (env CS_SEND_GUARD_BANNED wins)


class Sms(_Table):
    enabled: bool = False        # the ONE switch: SMS is on or off for this clone
    proxy_base: str = ""         # blank = use the kernel's endpoint (cs/config.py).
                                 # Declare a URL here only to point this clone at a
                                 # different proxy. (env key SMS_BUSINESS_ID iff enabled)


class Drive(_Table):
    scope: str = ""              # Shared Drive name/id; `all` stays a test-only CLI override


class EnvTable(_Table):
    platform_env_path: str = ""  # optional lowest-precedence env layer


class VonageConnection(BaseModel):
    """Explicit per-clone binding. Only env REFERENCES belong here, never secrets."""

    model_config = ConfigDict(extra="forbid", strict=True, hide_input_in_errors=True)
    enabled: bool = False
    api_key_env: str = ""
    api_secret_env: str = ""
    application_ids: list[str] = Field(default_factory=list)
    region: Literal["eu", "us", "ap"] = "eu"

    @field_validator("api_key_env", "api_secret_env")
    @classmethod
    def env_reference(cls, value: str) -> str:
        if value and not re.fullmatch(r"[A-Z_][A-Z0-9_]*", value):
            raise ValueError("must be an uppercase environment variable name")
        return value

    @field_validator("application_ids")
    @classmethod
    def applications(cls, values: list[str]) -> list[str]:
        normalized = []
        for value in values:
            try:
                canonical = str(UUID(value))
            except ValueError:
                raise ValueError("application IDs must be UUIDs") from None
            if value.lower() != canonical:
                raise ValueError("application IDs must use canonical UUID notation")
            if canonical in normalized:
                raise ValueError("application IDs must be unique")
            normalized.append(canonical)
        return normalized

    @model_validator(mode="after")
    def complete_binding(self):
        if self.enabled and not (self.api_key_env and self.api_secret_env and self.application_ids):
            raise ValueError("enabled Vonage requires both credential env references and application_ids")
        if self.api_key_env and self.api_key_env == self.api_secret_env:
            raise ValueError("API key and secret require distinct env references")
        return self


class Observability(BaseModel):
    """Explicit diagnostic-reader route; credentials remain in referenced env layers."""

    model_config = ConfigDict(extra="forbid", strict=True, hide_input_in_errors=True)
    reader_url: str = ""
    reader_token_env: str = ""
    monitor_config_path: str = ""
    log_level: Literal["DEBUG", "INFO", "WARNING", "ERROR", "CRITICAL"] = "DEBUG"

    @field_validator("monitor_config_path")
    @classmethod
    def monitor_path(cls, value: str) -> str:
        if value and (not Path(value).is_absolute() or any(part == ".." for part in Path(value).parts) or len(value) > 4096 or any(ord(char) < 32 for char in value)):
            raise ValueError("monitor_config_path must be a bounded absolute path")
        return value

    @field_validator("reader_token_env")
    @classmethod
    def token_reference(cls, value: str) -> str:
        if value and not re.fullmatch(r"[A-Z_][A-Z0-9_]*", value):
            raise ValueError("must be an uppercase environment variable name")
        return value

    @field_validator("reader_url")
    @classmethod
    def endpoint(cls, value: str) -> str:
        from urllib.parse import urlsplit
        if value:
            parts = urlsplit(value)
            if parts.scheme != "https" or not parts.hostname or parts.username or parts.password or parts.query or parts.fragment:
                raise ValueError("reader_url must be an HTTPS endpoint without credentials")
        return value

    @model_validator(mode="after")
    def complete_route(self):
        if bool(self.reader_url) != bool(self.reader_token_env):
            raise ValueError("reader_url and reader_token_env must be configured together")
        return self


class Connections(BaseModel):
    model_config = ConfigDict(extra="forbid", strict=True, hide_input_in_errors=True)
    vonage: VonageConnection = Field(default_factory=VonageConnection)


class LocalScripts(_Table):
    # Cron wrappers of this clone's own, as paths inside the clone. What they
    # start is a scheduled agent run (`cs/agent_run.py`), like what the
    # kernel's own wrapper starts. `[local_scripts] cron_denied` is read by
    # the stamping template, not here.
    agent_wrappers: list[str] = []


class Analysis(_Table):
    """`cs analysis run`: the engine's mail analysis on a subscription."""

    new_since: str = ""      # YYYY-MM-DD; new mail counts from here
    backlog_since: str = ""  # YYYY-MM-DD; empty = no backlog
    timezone: str = ""       # IANA name the night window is read in
    backlog_from: int = Field(default=23, ge=0, le=23)
    backlog_to: int = Field(default=4, ge=0, le=23)
    week_ceiling: float = Field(default=0.7, ge=0, le=1)
    model: str = "sonnet"


class Manifest(_Table):
    company: Company = Company()
    operator: Operator = Operator()
    engine: Engine = Engine()
    crm: Crm = Crm()
    producer: Producer = Producer()
    campaigns: Campaigns = Campaigns()
    knobs: Knobs = Knobs()
    sms: Sms = Sms()
    drive: Drive = Drive()
    analysis: Analysis = Analysis()
    env: EnvTable = EnvTable()
    connections: Connections = Field(default_factory=Connections)
    observability: Observability = Field(default_factory=Observability)
    local_scripts: LocalScripts = LocalScripts()


def find_manifest_path() -> Path | None:
    """Locate manifest.toml: `$CS_MANIFEST` (must exist if set — never silently
    substituted), else `./manifest.toml` in the cwd (the stamped-repo root,
    where every permission string runs from). None = no manifest (identity-
    bearing verbs will fail loudly downstream; `--help` still works)."""
    explicit = os.environ.get("CS_MANIFEST", "").strip()
    if explicit:
        p = Path(explicit).expanduser()
        if not p.exists():
            raise ManifestError(f"CS_MANIFEST points to a missing file: {p}")
        return p
    p = Path("manifest.toml")
    return p if p.exists() else None


def load_manifest(path: Path) -> Manifest:
    try:
        with open(path, "rb") as fh:
            data = tomllib.load(fh)
    except OSError as e:
        raise ManifestError(f"cannot read {path}: {e}") from None
    except tomllib.TOMLDecodeError as e:
        raise ManifestError(f"{path} is not valid TOML: {e}") from None
    try:
        return Manifest.model_validate(data)
    except ValidationError as e:
        if any(err["loc"] and err["loc"][0] == "observability" for err in e.errors()):
            locations = ", ".join(".".join(map(str, err["loc"])) for err in e.errors())
            raise ManifestError(
                f"{path} failed validation at {locations}: observability requires strict "
                "known fields, a DEBUG/INFO/WARNING/ERROR/CRITICAL log level, "
                "an HTTPS reader URL without credentials and a credential env reference"
            ) from None
        if any(err["loc"] and err["loc"][0] == "connections" for err in e.errors()):
            # Validation can encounter a secret pasted where a reference belongs.
            # Never let pydantic's input repr expose it in CLI errors.
            locations = ", ".join(".".join(map(str, err["loc"])) for err in e.errors())
            raise ManifestError(
                f"{path} failed validation at {locations}: connections require strict "
                "known fields, env variable references, HTTPS diagnostic routes, a supported region and UUID "
                "application IDs; enabled Vonage requires both references and an allowlist"
            ) from None
        raise ManifestError(f"{path} failed validation:\n{e}") from None


def settings_overrides(m: Manifest) -> dict:
    """Flatten the manifest into Settings field values (the manifest layer).

    Empty strings mean "not declared" and are skipped, so kernel defaults
    (e.g. imap.gmail.com) survive a sparse manifest; numeric/bool knobs are
    always carried (their sub-model defaults equal the kernel defaults, so
    an omitted table is a no-op)."""
    out: dict = {}
    out["connections"] = m.connections.model_dump()
    out["observability"] = m.observability.model_dump()

    def put(key: str, val) -> None:
        if isinstance(val, str):
            if val:
                out[key] = val
        elif val is not None:
            out[key] = val

    put("company_name", m.company.name)
    put("company_display_name", m.company.display_name)
    put("email_from_name", m.company.from_name)
    put("slug", m.company.slug)
    put("prog_name", m.company.prog_name)

    put("email_address", m.operator.email_address)
    # A TOML list flattened to the comma-separated form every other multi-value
    # setting uses (`system_senders`, `excluded_campaign`), so one parser serves
    # the manifest layer and an env override alike. Entries are validated in
    # `Settings`, not here: a list is a shape, an address is a rule.
    put("read_mailboxes", ", ".join(str(a).strip() for a in m.operator.read_mailboxes
                                    if str(a).strip()))
    put("imap_host", m.operator.imap_host)
    put("imap_port", m.operator.imap_port)
    put("smtp_host", m.operator.smtp_host)
    put("smtp_port", m.operator.smtp_port)

    put("engine_owner_uid", m.engine.owner_uid)
    put("engine_ws_url", m.engine.ws_url)
    put("firebase_sa_path", m.engine.sa_path)
    put("accounts_default", m.engine.accounts.get("default", ""))
    put("founder_sweep_enabled", m.engine.founder_sweep.enabled)
    put("founder_sweep_account", m.engine.founder_sweep.account)
    for name in Analysis.model_fields:
        put(f"analysis_{name}", getattr(m.analysis, name))

    put("crm_adapter", m.crm.adapter)
    if m.crm.shopify is not None:
        put("shopify_api_version", m.crm.shopify.api_version)
        put("shopify_env_prefix", m.crm.shopify.env_prefix)

    put("producer_adapter", m.producer.adapter)
    if m.producer.mrcall_tracking is not None:
        put("agent_prompt_py", m.producer.mrcall_tracking.script_path)
        put("agent_prompt_python", m.producer.mrcall_tracking.python_path)

    put("excluded_campaign", m.campaigns.excluded_campaign)

    put("operator_workset_limit", m.knobs.operator_workset_limit)
    put("dedup_days", m.knobs.dedup_days)
    put("cron_fallback_model", m.knobs.cron_fallback_model)
    put("cron_fallback_budget_usd", m.knobs.cron_fallback_budget_usd)
    put("cs_triage_mode", m.knobs.cs_triage_mode)
    put("timezone", m.knobs.timezone)
    put("sms_hour", m.knobs.sms_hour)
    put("reminder_max", m.knobs.reminder_max)
    put("system_senders", m.knobs.system_senders)
    put("colleague_addresses", m.knobs.colleague_addresses)
    put("send_guard_min_chars", m.knobs.send_guard_min_chars)
    put("send_guard_banned_phrases", m.knobs.send_guard_banned_phrases)

    put("sms_enabled", m.sms.enabled)
    put("sms_proxy_base", m.sms.proxy_base)

    put("drive_scope", m.drive.scope)
    put("platform_env_path", m.env.platform_env_path)
    return out
