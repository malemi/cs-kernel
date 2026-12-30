"""Release-truth gate: package metadata, the changelog, the operator docs and the
gates `tests/run.sh` actually EXECUTES must agree.

Hermetic: reads files from this repo plus local git refs. No network, no engine,
no mailbox.

Each check is a drift class that has really happened:

1. the pyproject version owns a changelog SECTION with a real body and a
   re-collaudo tier — never a placeholder pointing at an ephemeral report
   (`v0.5.0` shipped as two lines saying the drafts were "in the agents'
   reports", which no reader of this repo can open);
2. the company-literal gate in `tests/run.sh` rejects every charter token IN
   THE PATTERN IT RUNS, and the case-sensitive `\\bHB\\b` leg still exists —
   asserting on the file's TEXT passes on a token left in a comment;
3. `docs/active-context.md` names BOTH the latest semver release tag and whether
   current HEAD is tagged — a docs-only commit after a release must not turn the
   release truth red, while calling `v0.4.0` latest after `v0.5.0` still fails;
4. `README.md` carries NO literal `cs-kernel@vX.Y.Z` install pin — every
   hardcoded tag ever written there went stale (v0.6.0 survived two whole
   releases). Installs go through the dynamic resolver snippet
   (`git ls-remote --tags` feeding an `@${TAG}` install line), which must be
   present; the operational pin of the live clones stays recorded in
   `CHANGELOG.md` and must name a real release tag.
"""

from __future__ import annotations

import re
import subprocess
import tempfile
import tomllib
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]

SEMVER = r"\d+\.\d+\.\d+"

# Tier vocabulary CHANGELOG.md declares in its own header line:
# "which clones must re-collaudo and at which tier (… static / +live read-only / full)".
COLLAUDO_TIERS = ("static", "live read-only", "full")

# Charter §1 tokens: the company literals the gate must reject. The same list has
# to appear in the kernel charter's documented grep AND in the pattern tests/run.sh runs.
COMPANY_TOKENS = (
    "mrcall\\.ai",
    "cafe124",
    "124-cs",
    "centralix",
    "/home/mal",
    "mario",
    "alemi",
)
# The shared-drive literal, grepped case-SENSITIVELY as its own leg.
HB_TOKEN = "\\bHB\\b"

# A release entry states why, what, and the re-collaudo tier. The v0.5.0
# placeholder that prompted this gate was 2 non-blank lines / ~126 chars.
MIN_BODY_LINES = 5
MIN_BODY_CHARS = 300

# The tier is stated on the re-collaudo marker line or in its wrapped
# continuation; the marker plus five lines covers both the bullet shape
# ("- **Re-collaudo:** …") and the heading shape ("### Re-collaudo").
COLLAUDO_WINDOW = 6

# `grep [-flags] '<pattern>' cs/` — the invocation shape of the charter gate.
GREP_CALL_RE = re.compile(r"grep\s+(?P<opts>(?:-{1,2}\S+\s+)*)'(?P<pattern>[^']*)'\s+cs/")

# Explicit release-state markers. "Latest release" and "HEAD" are different
# facts: after a docs-only commit v0.5.0 can remain the latest immutable release
# while HEAD is (truthfully) untagged.
LATEST_RELEASE_RE = re.compile(
    rf"latest release tag:\s*`(?P<tag>v{SEMVER})`", re.I
)
HEAD_UNTAGGED_RE = re.compile(r"current HEAD status:\s*untagged\b", re.I)
HEAD_TAGGED_RE = re.compile(
    rf"current HEAD status:\s*tagged as\s*`(?P<tag>v{SEMVER})`", re.I
)

# Published release tags never move. Pin each object so a force-move cannot
# be described away in prose.
# Frozen but unpublished candidates are not required public Git refs.
# Preserve their objects whenever these exact local refs are available.
LOCAL_CANDIDATE_TARGETS = {
    "v0.76.0": "06568d5e0fdd848876e64603e59f98e9dc686d12",
    "v0.75.1": "78faeab178ffb3d1d491e3d076509fedb582af55",
    "v0.75.0": "6022ec6fd96a07d5db99068553ae0a5dd05ea893",
    "v0.73.2": "9879c291f87e41d475694aa3340ee116c4936e4c",
    "v0.73.3": "775f3d997cae8c903230efcc6cae80b74917008c",
    "v0.74.0": "e47ef9055ad7dac98346f1d664e5c4366697c9f4",
    "v0.73.1": "c19aaf823c63f963043b6adb65226cea660da892",
    "v0.73.0": "fda94ebdc6894ee0c0a52d7202f56209081913e5",
    "v0.72.0": "2db636e41f6b96238c742d64e7c6897b582a4372",
    "v0.71.0": "c24ec85775ac352f91ea303ee7ac753c336dd404",
    "v0.70.1": "bb29c7928be66279b67cf6b451c6b0992dd85ac6",
    "v0.70.0": "85d429d76e9e4d24da8803dba085f94643caaa08",
    "v0.69.1": "782f0e775cb9e2ecb45ddcae85b457b838ff1fdf",
    "v0.69.0": "cb7d11de866ed74afb6f31715aa48bd6980317c9",
    "v0.68.0": "91111d6ef181567958185e4936eb6ab908eaa811",
    "v0.67.0": "b8e195229b841609d3c855b433f784ebd4941f61",
    "v0.66.2": "d13b75b6cf23b9a373d60e7d138405a84dc4710b",
    "v0.66.1": "16f646662f87c5fdde026bd4ee0da3f6a5327c0a",
    "v0.66.0": "b29767e40ac5b0f9f744a7b3cd70d6edc9796b16",
    "v0.64.0": "62160cfe71d646d46130dbaf11e5e90ade968c53",
    "v0.65.0": "8ec397801c8eb5b05def518c9fe6f0013d4021a7",
    "v0.63.0": "cb7bd930bb4cd3363b3126e84f844a95be8fcb06",
    "v0.62.0": "d1fa8c8218cb852093d6c551dd552cab20309afc",
    "v0.61.2": "118903739220168c7195072d5d0ecfc98691596f",
    "v0.61.1": "32d9867b1a9c55150aa0872cb9242ff37fa2e06a",
    "v0.61.0": "eff4d9b70c55255315276709f24f058cce4dbfc5",
    "v0.60.0": "9c69b9936f96531e430f36c6535eb5a909592291",
    "v0.59.0": "ec7d84f8414e0df441bf9eef9a0c57c2f628626b",
    "v0.58.0": "77bef421623fbb85b2263d8dbbad676a5d7bf019",
    "v0.57.0": "e3e879974d6eab078395e51c2bf741e852821aa3",
}

IMMUTABLE_TAG_TARGETS = {
    "v0.81.0": "9993c0551670e88689dabd9b10c1b026b1f5fbe2",
    "v0.80.0": "1373773fbfdb72d396aa799ebb6bad1c53ac720a",
    "v0.79.0": "515198fd6ae8024b74fa4c5d00c4521f74752fcc",
    "v0.78.2": "a2906edb80f4c633f298e41e8742e1217524fe14",
    "v0.78.1": "03785fdc70f57ae7eef19031c88931bbbe92415a",
    "v0.78.0": "b844ddf78f97d75506bfba5b92cfc0bc17bbefaf",
    "v0.77.1": "feafef4a338095e291ae639904f63feb6075c907",
    "v0.77.0": "1dfeca586352e60449a9eb658aebbd5aa82e68a5",
    "v0.76.1": "6b5fa007c8c0fa98c0d5f5a05a76052eea3f3d0f",
    "v0.53.0": "4f4f027fac51d676b369548021a387d136be4917",
    "v0.52.0": "3c0e78c533db91a17bd390657de58cf6931b5c73",
    "v0.51.0": "560920726ee17b56249a56c0ca992dc20b20fb55",
    "v0.50.0": "29ab764432bc5fbf962471f4cadb5d950e17ebf1",
    "v0.49.0": "1aea012acd6eb279b470e935b5e4ea8e6f0b06fe",
    "v0.48.0": "fd669008a0b5092edb455f076c5b4c1878c51f6a",
    "v0.47.0": "fef680e4efdc6bfc361f7454321b83b9ca519306",
    "v0.46.1": "2f4b07f0b87a7967cc62d0d6b3aad5fd645f7ec0",
    "v0.46.0": "82e611f47e09e44033ac608bd29daf5601886ea7",
    "v0.45.0": "a3e7aff4d80a1537fbe91c70e3085d4aa94c13fc",
    "v0.44.0": "4ca6ea15a4353c27b118231fd2930c7c69cf038d",
    "v0.43.0": "ead47a6a0f106885d2a4c49629b5dbed9c7f0492",
    "v0.42.0": "d119dd89845bce90e05d23e2331fef04e1082d23",
    "v0.41.0": "0e50f245c0143c62f3ec8e65ea9974bba722097c",
    "v0.40.0": "d6c5c6acf7ba4c1eb60d6a5e9fddf297b097c37f",
    "v0.39.0": "d932a7ae2bdf0be459038870db540f62867d3e14",
    "v0.38.0": "28f7a3cd373f2e11e373395098edd33b47b4edae",
    "v0.37.0": "4832bef3a2e0a1e0d74c5229f4fbb3840c6ce5b1",
    "v0.36.0": "ef757de1793c835c4444385927a1c94e2fdfd44f",
    "v0.35.0": "361325b6a0bffbf93fd187375f3b20ea5b522aa8",
    "v0.34.0": "63d8cadc888014b302eb09bd1c62daa73e2a686b",
    "v0.33.0": "02f7c2742dae2e517bc1532e4cb4163ce09fb8c8",
    "v0.5.0": "038d7e59dd4ec0959cb190e060271041575f2dc9",
    "v0.5.1": "b2f07b29623a2cf4fa4d46c370fac02617833716",
    "v0.8.0": "77e82cdfa99a7aa747cef1876c7ed1fa22003376",
    "v0.8.1": "04d6e0a4e1e88e0448a3d9c997fb01761893087a",
    "v0.9.0": "5997c08e7f71fafb22850a876a23607caeb12544",
    "v0.9.1": "abdd6f1d959b58b47bb689220b3ecb087bdafe0f",
    "v0.9.2": "23711773c500e6db221bc9615f4f4960fb560cc5",
    "v0.9.3": "859dc1e8f2941f879fee4951063593d96b62c32f",
    "v0.9.4": "15d09ea3c5d06658f3e34cf253d424ec37547fd9",
    "v0.9.5": "4db460e3631024c5f1320b275f7e591aea4a45d2",
    "v0.9.6": "e24128d4e1ec85d5137d06eb6ec6bf74b0106b04",
    "v0.10.0": "6dc6cda098db1ae3c391841751fadfe144e4f877",
    "v0.11.0": "16f25f3e4b4afa143977b58e5d9005683a0c2c27",
    "v0.11.1": "ef03ec1072eeb0a566beae7aff3e821ff5811bee",
    # v0.12.0 was published without being pinned here — the post-tag step was
    # skipped, and this dict only checks the tags it lists, so nothing went red.
    # Recorded now, at the first release that noticed.
    "v0.12.0": "1817fbf346c91a8523719732d5992d00f16d11bd",
    "v0.13.0": "b91aeb6507dac53f84afb94ed1d1af795fd2f544",
    "v0.14.0": "4cef2159dd92c2580fb4550fd8c8e60fde5106ab",
    "v0.15.0": "fdd4c89702eca78f62e8bf584982e9d2d608794f",
    "v0.16.0": "81f4a9c55109405feb7f1357596417b421387e4e",
    "v0.17.0": "024a62bb7c92b1356338d659b01ace519bbfa040",
    "v0.18.0": "f7aafdd81a8b2dd302dfa433dd890ae0f64b6e79",
    "v0.19.0": "13a91f14928bf435d3fad10f1c3172252178261b",
    "v0.20.0": "612b5d3be49b3c197cdaceaadccc590413488346",
    "v0.21.0": "6a456c7326b5eb7390a54f8e8cfc63b5c26e6d6d",
    "v0.22.0": "503b2229399a6f8033a842948204f5470732ad50",
    "v0.23.0": "d1b45187e17ffcd7757b5f0a921f0f79a3c78676",
    "v0.24.0": "a376a239ce86a9928fa9d2a13c51056719d37315",
    "v0.25.0": "f0a416efc8c49556fde4df30aeb91b1d346e42c2",
    "v0.26.0": "46f2648c805cb201c65f417149dcb8d96faa3f20",
    "v0.27.0": "430c6796dfb301c43078386c167f95c394bc09a6",
    "v0.28.0": "76f665654254244ed84860094325f6637b59733a",
    "v0.29.0": "dbcef239f8ce5a0f4a5329460dd909d9198df7e1",
    "v0.30.0": "75a9501c99b63746d65113718866435f672a0a1e",
}

# A published tag must install as the version it claims: `git show
# <tag>:pyproject.toml` has to declare the tag's own number, or a clone
# pinned at vX.Y.Z reports something else from `cs --version` and from
# `pip show`, and the collaudo's "Installed" column lies.
#
# The exceptions below are IMMUTABLE MISTAKES, recorded rather than hidden —
# the tags cannot be moved, so the registry is the only honest place to keep
# them. Nothing may be added here without an operator decision; a NEW
# mismatch is a release bug to fix before tagging, not an entry to append.
TAG_VERSION_EXCEPTIONS = {
    # Historical, found by this gate the day it was written — the drift is
    # older than the incident that prompted it, which is the point of
    # writing gates instead of remembering rules.
    "v0.4.0": "0.3.7",
    "v0.5.0": "0.4.5",
    # 2026-08-16: v0.6.1 and v0.7.0 were both cut without bumping
    # pyproject.toml, so each installs and reports 0.6.0 — including from
    # the `cs --version` that v0.7.0 exists to add. Fixed forward by
    # v0.7.1, which is also where this gate lands.
    "v0.6.1": "0.6.0",
    "v0.7.0": "0.6.0",
    # 2026-08-19: v0.8.0 was tagged and pushed straight from the feature
    # commit, skipping the release commit, so pyproject still said 0.7.1.
    # Same class as v0.6.1/v0.7.0; fixed forward by v0.8.1 (operator
    # decision, 2026-08-19).
    "v0.8.0": "0.7.1",
    # 2026-08-28: v0.32.0 was tagged on the merge commit before the version
    # bump landed, so it installs and reports 0.31.0. Same class as the four
    # above, and already published — so it is recorded, not moved. Fixed
    # forward by v0.32.1, whose whole content is the version string.
    "v0.32.0": "0.31.0",
}

PIN_RE = re.compile(rf"cs-kernel@v(?P<v>{SEMVER})")
PIN_MARKER_LABEL = "current operational pin"

# The dynamic install snippet the README must carry instead of a literal pin.
RESOLVER_MARKS = ("git ls-remote --tags", "@${TAG}")


# --------------------------------------------------------------------------- #
# 1. changelog completeness
# --------------------------------------------------------------------------- #
def check_changelog_entry(changelog: str, release: str) -> tuple[int, str]:
    """The section for `release` has a real body and names a re-collaudo tier."""
    lines = changelog.splitlines()
    version_re = re.compile(rf"(?<![\w.]){re.escape(release)}(?![\w.])")
    start = next(
        (i for i, ln in enumerate(lines) if ln.startswith("## ") and version_re.search(ln)),
        None,
    )
    assert start is not None, (
        f"{release} (the pyproject version) has no '## …{release}…' heading in CHANGELOG.md"
    )
    end = next(
        (j for j in range(start + 1, len(lines)) if lines[j].startswith("## ")), len(lines)
    )
    body = lines[start + 1 : end]
    filled = [ln for ln in body if ln.strip()]
    text = "\n".join(filled)
    assert len(filled) >= MIN_BODY_LINES and len(text) >= MIN_BODY_CHARS, (
        f"the CHANGELOG.md section for {release} is a placeholder: {len(filled)} "
        f"non-blank line(s), {len(text)} chars (need >= {MIN_BODY_LINES} lines and "
        f">= {MIN_BODY_CHARS} chars). A release entry states why, what, and the "
        f"re-collaudo tier — not a pointer to a report this repo does not hold.\n"
        f"--- section body ---\n{text}\n--- end of section body ---"
    )

    tier = None
    for k, line in enumerate(body):
        if "collaudo" not in line.lower():
            continue
        window = " ".join(body[k : k + COLLAUDO_WINDOW]).lower()
        tier = next((t for t in COLLAUDO_TIERS if t in window), None)
        if tier:
            break
    assert tier is not None, (
        f"the CHANGELOG.md section for {release} has no re-collaudo line naming a "
        f"tier ({' / '.join(COLLAUDO_TIERS)}). Every entry states which clones must "
        f"re-collaudo and at which tier (design brief §6.6)."
    )
    return len(filled), tier


# --------------------------------------------------------------------------- #
# 2. the charter gate that actually executes
# --------------------------------------------------------------------------- #
def grep_legs(text: str) -> list[tuple[str, str]]:
    """(short flags, pattern) for every `grep … '<pattern>' cs/` invocation in `text`."""
    legs = []
    for m in GREP_CALL_RE.finditer(text):
        flags = "".join(
            opt.lstrip("-") for opt in m.group("opts").split() if not opt.startswith("--")
        )
        legs.append((flags, m.group("pattern")))
    return legs


def _best_leg(legs: list[tuple[str, str]]) -> tuple[str, str]:
    """The leg carrying the most company tokens — the company-literal gate."""
    return max(legs, key=lambda leg: sum(t in leg[1] for t in COMPANY_TOKENS))


def load_charter(root: Path, index_file: str) -> str:
    index_path = (root / index_file).resolve()
    assert index_path.is_relative_to(root.resolve()), "charter index escapes repository"
    index = index_path.read_text(encoding="utf-8")
    links = set(re.findall(r"\[kernel charter\]\(([^)]+)\)", index, re.I))
    if not links:
        assert grep_legs(index), "index declares no kernel charter link or inline gate"
        return index
    assert len(links) == 1, "index declares ambiguous kernel charter links"
    path = (index_path.parent / links.pop()).resolve()
    assert path.is_relative_to(root.resolve()), "kernel charter link escapes repository"
    assert path.is_file(), "kernel charter link does not name a file"
    return path.read_text(encoding="utf-8")


def check_executing_charter_gate(runner: str, charter: str) -> None:
    runner_legs = grep_legs(runner)
    assert runner_legs, (
        "could not parse a single `grep … '<pattern>' cs/` invocation out of "
        "tests/run.sh: this gate cannot verify a gate it cannot read. Fix the "
        "parser or the runner — do not let it pass silently."
    )
    flags, pattern = _best_leg(runner_legs)
    missing = [t for t in COMPANY_TOKENS if t not in pattern]
    assert not missing, (
        f"the company-literal grep tests/run.sh EXECUTES does not reject {missing}. "
        f"Executed pattern: {pattern!r}. A token that survives only in a comment or "
        f"in prose gates nothing."
    )
    assert "i" in flags, (
        f"the company-literal grep must run case-insensitively (-i), or 'cafe124' "
        f"misses 'CAFE124'; flags parsed from tests/run.sh: {flags!r}"
    )

    hb_legs = [leg for leg in runner_legs if HB_TOKEN in leg[1]]
    assert hb_legs, (
        f"tests/run.sh executes no grep over cs/ carrying {HB_TOKEN!r}: the "
        f"shared-drive literal leg is gone. Patterns found: {[p for _, p in runner_legs]}"
    )
    assert any("i" not in f for f, _ in hb_legs), (
        f"the {HB_TOKEN!r} leg must stay case-SENSITIVE, or the lowercase 'hb' path "
        f"segment false-positives; flags found: {[f for f, _ in hb_legs]}"
    )

    charter_legs = grep_legs(charter)
    assert charter_legs, (
        "The kernel charter documents no `grep … '<pattern>' cs/` command, so the charter and "
        "the executable gate can no longer be compared."
    )
    _, charter_pattern = _best_leg(charter_legs)
    charter_missing = [t for t in COMPANY_TOKENS if t not in charter_pattern]
    assert not charter_missing, (
        f"the grep documented in the kernel charter omits {charter_missing}; charter and "
        f"executing gate must reject the same tokens. Documented pattern: "
        f"{charter_pattern!r}"
    )
    assert any(HB_TOKEN in p for _, p in charter_legs), (
        f"the grep documented in the kernel charter omits {HB_TOKEN!r}"
    )


# --------------------------------------------------------------------------- #
# 3. release refs and current HEAD are separate facts
# --------------------------------------------------------------------------- #
def _git(*args: str) -> list[str]:
    """Run one read-only git query and return its non-blank output lines."""
    proc = subprocess.run(
        ["git", "-C", str(ROOT), *args],
        capture_output=True,
        text=True,
    )
    assert proc.returncode == 0, (
        f"`git {' '.join(args)}` failed (rc={proc.returncode}): "
        f"{proc.stderr.strip()!r}. This gate reads real refs; it does not skip."
    )
    return [line.strip() for line in proc.stdout.splitlines() if line.strip()]


def _version_key(tag: str) -> tuple[int, int, int]:
    return tuple(  # type: ignore[return-value]
        int(part) for part in tag.removeprefix("v").split(".")
    )


def version_tags() -> list[str]:
    """All local semver tags, newest version first."""
    tags = [tag for tag in _git("tag", "--list") if re.fullmatch(rf"v{SEMVER}", tag)]
    return sorted(tags, key=_version_key, reverse=True)


def version_tags_at_head() -> list[str]:
    """Semver tags pointing exactly at current HEAD."""
    return [
        tag
        for tag in _git("tag", "--points-at", "HEAD")
        if re.fullmatch(rf"v{SEMVER}", tag)
    ]


def check_tag_versions(tags: list[str]) -> list[str]:
    """Every release tag must ship a pyproject declaring that same version.

    Returns the tags checked clean. A mismatch that is not in
    TAG_VERSION_EXCEPTIONS fails: it means a tag was cut without bumping
    `pyproject.toml`, so the package installs under the previous number
    while claiming to be the new one.
    """
    checked = []
    for tag in tags:
        raw = "\n".join(_git("show", f"{tag}:pyproject.toml"))
        declared = tomllib.loads(raw)["project"]["version"]
        expected = tag[1:]
        if declared == expected:
            checked.append(tag)
            continue
        known = TAG_VERSION_EXCEPTIONS.get(tag)
        assert known == declared, (
            f"{tag} ships pyproject version {declared!r}, expected {expected!r} — "
            f"a clone pinned at {tag} would install and report {declared}. "
            "Bump pyproject.toml in the release commit BEFORE tagging; only an "
            "already-published tag may be recorded in TAG_VERSION_EXCEPTIONS, "
            "and only by operator decision."
        )
    return checked


def tag_commit(tag: str) -> str:
    lines = _git("rev-parse", f"{tag}^{{commit}}")
    assert len(lines) == 1, f"expected one commit for {tag}, got {lines}"
    return lines[0]


def check_immutable_tag_targets(actual: dict[str, str]) -> list[str]:
    """Published anchors never move, even if prose and HEAD move together."""
    for tag, expected in IMMUTABLE_TAG_TARGETS.items():
        assert tag in actual, f"immutable release tag {tag} is missing"
        assert actual[tag] == expected, (
            f"immutable release tag {tag} moved: expected {expected}, got {actual[tag]}"
        )
    return sorted(actual)



def collect_tag_targets(tags: list[str], resolve=None):
    resolve = tag_commit if resolve is None else resolve
    published = {tag: resolve(tag) for tag in IMMUTABLE_TAG_TARGETS}
    candidates = {tag: resolve(tag) for tag in LOCAL_CANDIDATE_TARGETS if tag in tags}
    return published, candidates


def check_local_candidate_targets(actual: dict[str, str]) -> list[str]:
    for tag, value in actual.items():
        assert tag in LOCAL_CANDIDATE_TARGETS, f"unknown local candidate {tag}"
        expected = LOCAL_CANDIDATE_TARGETS[tag]
        assert value == expected, f"frozen local candidate {tag} moved: expected {expected}, got {value}"
    return sorted(actual)


def check_release_state(
    active: str, tags: list[str], head_tags: list[str]
) -> tuple[str, list[str]]:
    """Active context agrees with latest release and current HEAD separately."""
    assert tags, "repository has no semver release tags"
    latest = tags[0]
    claims = {m.group("tag") for m in LATEST_RELEASE_RE.finditer(active)}
    assert claims == {latest}, (
        f"docs/active-context.md must contain exactly "
        f"'Latest release tag: `{latest}`'; "
        f"found {sorted(claims) or 'no explicit claim'}"
    )

    says_untagged = bool(HEAD_UNTAGGED_RE.search(active))
    claimed_head_tags = {m.group("tag") for m in HEAD_TAGGED_RE.finditer(active)}
    assert not (says_untagged and claimed_head_tags), (
        "docs/active-context.md claims HEAD is both tagged and untagged"
    )
    if head_tags:
        assert claimed_head_tags == set(head_tags), (
            f"HEAD carries {head_tags}, but active context claims "
            f"{sorted(claimed_head_tags) or 'no HEAD tag'}"
        )
    else:
        assert says_untagged, (
            "current HEAD has no semver tag; active context must contain the explicit "
            "marker `Current HEAD status: untagged`"
        )
        assert not claimed_head_tags
    return latest, head_tags


def _expect_assertion(fn, needle: str) -> None:
    try:
        fn()
    except AssertionError as exc:
        assert needle in str(exc), f"negative proof failed for the wrong reason: {exc}"
    else:
        raise AssertionError(f"negative proof did not fail: expected {needle!r}")


def prove_release_state_negatives(
    active: str, tags: list[str], head_tags: list[str], actual_targets: dict[str, str]
) -> int:
    """Prove the gate rejects its own two highest-risk drift classes."""
    assert len(tags) >= 2, "negative proof needs an older release tag"
    stale = LATEST_RELEASE_RE.sub(
        f"Latest release tag: `{tags[1]}`", active, count=1
    )
    _expect_assertion(
        lambda: check_release_state(stale, tags, head_tags),
        "must contain exactly",
    )

    moved = dict(actual_targets)
    moved["v0.5.0"] = "0" * 40
    _expect_assertion(
        lambda: check_immutable_tag_targets(moved),
        "immutable release tag v0.5.0 moved",
    )
    return 2



def prove_candidate_ref_resolution() -> int:
    """A real public-only Git ref set must not require unshipped candidates."""
    objects = Path(_git("rev-parse", "--path-format=absolute", "--git-common-dir")[0]) / "objects"
    with tempfile.TemporaryDirectory() as directory:
        repo = Path(directory) / "refs.git"
        subprocess.run(["git", "init", "--bare", str(repo)], check=True, capture_output=True)
        (repo / "objects/info/alternates").write_text(str(objects) + "\n")
        def git(*args, input=None):
            return subprocess.run(["git", "--git-dir", str(repo), *args], input=input,
                                  text=True, capture_output=True)
        commands = "".join(f"create refs/tags/{tag} {value}\n" for tag, value in IMMUTABLE_TAG_TARGETS.items())
        assert git("update-ref", "--stdin", input=commands).returncode == 0
        def resolve(tag):
            result = git("rev-parse", f"{tag}^{{commit}}")
            assert result.returncode == 0, f"missing Git release tag {tag}"
            return result.stdout.strip()
        published, candidates = collect_tag_targets(list(IMMUTABLE_TAG_TARGETS), resolve)
        check_immutable_tag_targets(published)
        assert candidates == {} and check_local_candidate_targets(candidates) == []
        tag = next(iter(LOCAL_CANDIDATE_TARGETS))
        assert git("update-ref", f"refs/tags/{tag}", LOCAL_CANDIDATE_TARGETS[tag]).returncode == 0
        _, candidates = collect_tag_targets([*IMMUTABLE_TAG_TARGETS, tag], resolve)
        assert check_local_candidate_targets(candidates) == [tag]
        assert git("update-ref", f"refs/tags/{tag}", next(iter(IMMUTABLE_TAG_TARGETS.values()))).returncode == 0
        _, moved = collect_tag_targets([*IMMUTABLE_TAG_TARGETS, tag], resolve)
        _expect_assertion(lambda: check_local_candidate_targets(moved), "frozen local candidate")
        published_tag = next(iter(IMMUTABLE_TAG_TARGETS))
        assert git("update-ref", "-d", f"refs/tags/{published_tag}").returncode == 0
        _expect_assertion(lambda: collect_tag_targets([], resolve), "missing Git release tag")
    return 4


# --------------------------------------------------------------------------- #
# 4. README install pins
# --------------------------------------------------------------------------- #
def operational_pins(changelog: str) -> list[str]:
    """Tags CHANGELOG.md records on its '<current operational pin>' marker line."""
    pins: list[str] = []
    for line in changelog.splitlines():
        if PIN_MARKER_LABEL in line.lower():
            pins.extend(m.group(1) for m in re.finditer(rf"v({SEMVER})", line))
    return pins


def check_readme_install(readme: str, changelog: str, tags: list[str]) -> list[str]:
    hardcoded = sorted({m.group("v") for m in PIN_RE.finditer(readme)})
    assert not hardcoded, (
        f"README.md hardcodes cs-kernel@v{', v'.join(hardcoded)}; every literal "
        f"pin ever written there went stale. Use the dynamic resolver snippet "
        f"({RESOLVER_MARKS[0]!r} feeding an {RESOLVER_MARKS[1]!r} install line)."
    )
    for mark in RESOLVER_MARKS:
        assert mark in readme, (
            f"README.md has no dynamic install snippet: {mark!r} not found. "
            f"Without it a reader has no install line at all."
        )
    pins = operational_pins(changelog)
    assert pins, (
        f"CHANGELOG.md has no '{PIN_MARKER_LABEL}' line naming a vX.Y.Z tag; the "
        f"operational pin of the live clones must stay recorded there."
    )
    missing = sorted(p for p in pins if f"v{p}" not in tags)
    assert not missing, (
        f"CHANGELOG.md records operational pin(s) v{', v'.join(missing)} that "
        f"match no existing release tag."
    )
    return pins


def prove_readme_install_negative(readme: str, changelog: str, tags: list[str]) -> int:
    doctored = readme + (
        '\nuv pip install "cs-kernel @ git+https://github.com/malemi/cs-kernel@v0.0.1"\n'
    )
    _expect_assertion(
        lambda: check_readme_install(doctored, changelog, tags),
        "hardcodes cs-kernel@v0.0.1",
    )
    return 1


def prove_charter_negatives(runner: str, charter: str) -> int:
    count = 0
    for token in COMPANY_TOKENS:
        _expect_assertion(
            lambda token=token: check_executing_charter_gate(runner.replace(token, ""), charter),
            "does not reject",
        )
        _expect_assertion(
            lambda token=token: check_executing_charter_gate(runner, charter.replace(token, "")),
            "omits",
        )
        count += 2
    _expect_assertion(
        lambda: check_executing_charter_gate(runner.replace(HB_TOKEN, ""), charter),
        "shared-drive literal leg is gone",
    )
    with tempfile.TemporaryDirectory() as directory:
        root = Path(directory)
        (root / "AGENTS.md").write_text("[kernel charter](missing.md)", encoding="utf-8")
        _expect_assertion(lambda: load_charter(root, "AGENTS.md"), "does not name a file")
        (root / "AGENTS.md").write_text("[kernel charter](../outside.md)", encoding="utf-8")
        _expect_assertion(lambda: load_charter(root, "AGENTS.md"), "escapes repository")
        (root / "AGENTS.md").write_text("No charter routing.", encoding="utf-8")
        _expect_assertion(lambda: load_charter(root, "AGENTS.md"), "no kernel charter link")
    return count + 4


def main() -> None:
    project = tomllib.loads((ROOT / "pyproject.toml").read_text(encoding="utf-8"))
    version = project["project"]["version"]
    release = f"v{version}"
    changelog = (ROOT / "CHANGELOG.md").read_text(encoding="utf-8")
    active = (ROOT / "docs" / "active-context.md").read_text(encoding="utf-8")
    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    profile = (ROOT / "docs" / ".doc-profile").read_text(encoding="utf-8")
    m = re.search(r"^index_file\s*=\s*(\S+)", profile, re.M)
    assert m, "docs/.doc-profile declares no index_file; cannot locate the charter"
    charter = load_charter(ROOT, m.group(1))
    runner = (ROOT / "tests" / "run.sh").read_text(encoding="utf-8")

    body_lines, tier = check_changelog_entry(changelog, release)
    check_executing_charter_gate(runner, charter)
    tags = version_tags()
    head_tags = version_tags_at_head()
    latest, head_tags = check_release_state(active, tags, head_tags)
    tag_versions = check_tag_versions(tags)
    actual_targets, candidate_targets = collect_tag_targets(tags)
    immutable = check_immutable_tag_targets(actual_targets)
    candidates = check_local_candidate_targets(candidate_targets)
    negative_proofs = prove_release_state_negatives(
        active, tags, head_tags, actual_targets
    )
    assert release in active, (
        f"{release} (the pyproject version) is not mentioned in docs/active-context.md"
    )
    pins = check_readme_install(readme, changelog, tags)
    negative_proofs += prove_readme_install_negative(readme, changelog, tags)
    negative_proofs += prove_charter_negatives(runner, charter)
    negative_proofs += prove_candidate_ref_resolution()

    print(
        f"test_release_consistency: {release} — changelog section {body_lines} lines, "
        f"re-collaudo tier '{tier}'; executing charter grep carries "
        f"{len(COMPANY_TOKENS)} company tokens + {HB_TOKEN}; latest release "
        f"{latest}; HEAD {', '.join(head_tags) if head_tags else 'untagged'}; immutable "
        f"{', '.join(immutable)}; {len(candidates)} frozen local candidates; "
        f"{negative_proofs} negative release proofs; README install "
        f"dynamic (no literal pin), operational pin "
        f"{', '.join('v' + p for p in pins)}; tag/pyproject match "
        f"{len(tag_versions)}/{len(tags)} ({len(TAG_VERSION_EXCEPTIONS)} recorded exceptions)"
    )


if __name__ == "__main__":
    main()
