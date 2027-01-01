# Release & upgrade procedure — and every place a version number lives

Why this file exists: on 2026-08-19 a single upgrade surfaced SEVEN stale
version claims across the kernel and the two clones (`v0.2.0`, `v0.3.0`,
`v0.5.1` ×3, a wizard default two releases behind, a README pin two releases
behind) plus a tag published without its release commit. Each one had been
"updated by hand at each release". Hand-updated version literals rot;
this file is the procedure that finds them all, every time.

**The rule: a version number may appear only where a procedure step OWNS
it.** Anything else is either derived (computed from the owner), historical
(append-only records, never edited), or a defect.

## Installed packages are immutable release artifacts

Never modify Python or resources inside an installed `cs-kernel` package, use a
source `PYTHONPATH` overlay for normal clone execution, or retain a release number
after replacing its code. Recover required fixes into canonical source, review
and test them, then publish a new immutable tag and install that tag normally.
Company-authored configuration remains outside the kernel package.

`cs verify-install --json` resolves the clone requirements Git tag independently
and compares actual imported package bytes with that commit's Git objects.
Modified, missing, extra, symlinked or shadowed files, editable installs, wrong
version/commit and inconsistent lock claims fail verification. Installed RECORD
and a dirty reference worktree cannot bless edits. Only bytecode caches are
excluded. Default remote reference retrieval needs network access; unavailable
reference is a failure, not clean evidence. An explicit offline reference uses
all three flags: `--reference-repo PATH --tag TAG --expected-commit SHA`.

A supported upgrade must remove obsolete unrecorded package files as well as
replace registered files. Rebuild a clean environment from retained dependency
versions when reinstalling alone would leave extras. Capture rollback first and
coordinate in-flight jobs; install through the package manager, never a file
copy. Verify both actual clone interpreters from outside source checkout paths,
then prove lock-only rebuilding and compare complete installed package payloads.
Prepublication FULL uses the exact frozen local release commit and clean built
artifact; record that candidate state, then complete public-tag provenance after
publication. Keep the same tested code and truthful version throughout.

An independent subscription analysis job can use the live clone environment
even when the operator is paused. Capture its active cron entry, suspend it
and drain the whole job before modifying that environment, including on
rollback. Follow the restoration check in the clone upgrade procedure below.
For engine switches, suspend the associated analysis cron, hold its lock and
wait for engine preparation to finish. The dev96 forward move script performs
these steps and verifies restoration. Its rollback can proceed when a bounded
wait expires, so confirm drainage independently before using it.
Check the original cron entry after a
failed move too. A FULL candidate check in a separate environment leaves the
installed environment intact and needs no analysis suspension.

## Paired kernel and hosted engine rollback

Capture the actual installed kernel and hosted engine pair before upgrading.
Pause and drain the affected jobs, upgrade the engine first and the kernel
last, reversing that order on rollback. Use the cohort rollback procedure for
the captured pair. If both rollback targets support the colleague roster, keep
the effective roster in the clone and every configured engine account. Verify
`scheduled_colleague_answers: 1`, the effective settings and their agreement
before resuming. If either rollback target predates roster support, clear the
roster in the clone and engine accounts while paused before reverting.
The active context records the installed baseline and the immediate target for
the next paired release separately. Preserve the analysis schedule's recorded
state, including an already suspended entry, across the move or rollback.

## The sweep — mandatory at every release AND every clone upgrade

Run in the kernel repo and in EVERY clone. Match ALL versions from `0.1.0`
up, not just the current one — the stale claim you are hunting is by
definition an old number:

```bash
grep -rInE '\bv?0\.[0-9]+\.[0-9]+\b' --exclude-dir=.git \
     --exclude-dir=.venv --exclude-dir=__pycache__ .
```

Classify every hit, no exceptions:
- **LIVE** — a claim about the present (a pin, a default, a stamped row, a
  marker line). Must agree with its owner below; fix it if it does not.
- **HISTORICAL** — CHANGELOG sections, `active-context-archive.md`, incident
  logs, `TAG_VERSION_EXCEPTIONS`, dated narrative. Never edited.
- **STRUCTURAL** — jinja templates (`{{ repo_kernel_version }}`), docstring
  examples, other products' versions (e.g. the mrcall-desktop app's
  `v0.1.29`). Leave alone.

The release or upgrade is done only when every LIVE hit agrees with its
owner. Not before.

## Version-claim inventory — kernel (this repo)

| Location | Owner step |
|---|---|
| `pyproject.toml` `version` | the release commit (the ONE hand-written number) |
| `CHANGELOG.md` "Current operational pin" marker | re-pin sign-off, after BOTH clones move |
| `CHANGELOG.md` `## vX.Y.Z` sections | append-only at release; never edited after |
| `docs/active-context.md` "Latest release tag / Current HEAD status" | release commit (tagged-as) + first post-tag commit (untagged) |
| `tests/test_release_consistency.py` `IMMUTABLE_TAG_TARGETS` | published release anchors stay mandatory; promote the verified public object at publication closure |
| `tests/test_release_consistency.py` `LOCAL_CANDIDATE_TARGETS` | first post-tag commit freezes an unpublished candidate; check its hash whenever its exact local ref exists |
| `tests/test_release_consistency.py` `TAG_VERSION_EXCEPTIONS` | operator decision only — records immutable mistakes |
| `README.md` install lines | NONE — literal pins are a gate failure; the snippet resolves the newest tag at run time |
| `cs/project_init.py` wizard pin default | NONE — derived from `kernel_version_bare()`; never a literal |

## Version-claim inventory — every clone

| Location | Owner step |
|---|---|
| `requirements.txt` pin | `cs update --pin <tag>` — **this is the truth; every other clone claim must agree with it** |
| `template-manifest.json` `init_data.repo_kernel_version` | `cs update --pin <tag>` (since `v0.29.0`) — bare number, no `v`, re-stamped in the same call that rewrites the pin line, and printed. On an upgrade TO `v0.29.0` the old pin verb runs, so re-run `cs update --pin` once on the new kernel |
| `manifest.toml` `[repo].kernel_version` | NONE — removed from the template in `v0.18.0`. Nothing parsed it and no gate checked it, so it was right only when somebody remembered. Delete the line from an existing clone at the next re-pin; `requirements.txt` is the pin |
| `requirements.lock` resolved commit | regenerate from the collaudo'd venv at every re-pin, and install it ALONE into a throwaway `uv venv` to prove it. Nothing enforces this: both clones' locks once resolved `v0.19.0`'s commit while `requirements.txt` said `v0.22.0`, so a venv rebuilt from the lock would have run a kernel three releases old |
| `docs/ARCHITECTURE.md` "Kernel pin" row | stamped clones: re-render; as-built clones (124-cs): edit the row at re-pin |
| `docs/active-context.md` pin claims (where present) | hand, at re-pin |

## Release (kernel) — in order

1. Everything to ship is committed; `bash tests/run.sh` green.
2. **Release commit**: bump `pyproject.toml`; write the `CHANGELOG.md`
   `## vX.Y.Z` section (why/what/migration/**Re-collaudo tier**, decided by
   what the release TOUCHES — see `AGENTS.md`); `active-context.md` claims
   `Latest release tag` + `Current HEAD status: tagged as` the new tag.
3. `git tag vX.Y.Z` **immediately** (the gate is red in the gap).
4. `bash tests/run.sh` again — gates verified AT the tag.
5. First post-tag commit: `active-context.md` back to `untagged`; freeze the
   exact unpublished tag object in `LOCAL_CANDIDATE_TARGETS`. Missing local-only
   candidate refs are permitted in public clones; present refs must still match.
   Published anchors in `IMMUTABLE_TAG_TARGETS` always require their real refs.
   After authorized publication and public-ref verification, promote the new
   object to that mandatory published registry without changing the tag.
6. **Run the sweep** (above) on the kernel.
7. Publish the reviewed release branch and exact tested tag under the operator's
   release authorization. When the release is based on main, publish main and
   the tag together. If main carries independently owned unreleased components,
   retain that main and publish the tested release branch explicitly; record the
   boundary and do not claim main integration. Do not merge untested source into
   a frozen artifact merely to align branch ancestry. A published tag never moves;
   a tag published by mistake is recorded in `TAG_VERSION_EXCEPTIONS` and
   fixed forward, never deleted.

## Upgrade (each clone) — in order

Before changing the installed environment, inspect the clone's operator and
analysis cron entries. Pause and drain the operator. If the analysis entry is
active, record its exact line and remove it with `cs analysis uninstall`.
Verify its removal. Wait for the full analysis job to release `analysis.lock`,
including any successive backlog batches. Hold the lock through installation
or rollback to exclude a new lock-bound job. Prevent manual analysis starts
during this window. The cohort installer itself excludes only the operator.
Keep the recorded analysis entry suspended until the live environment passes
the installation checks or recovery restores a verified working environment.

1. **`cs update` — that is the whole upgrade** (since `v0.9.2`). It offers
   the newest tag (`Found new tag … Update? [y/N]`); on "y" it re-pins,
   runs `uv pip install`, re-execs on the new kernel and refreshes the
   templates. `cs --version` must then print the tag's number. Use
   `cs update --pin <tag>` + `uv pip install -r requirements.txt` ONLY for
   a specific version — above all a rollback; **never `pip install`**: a
   venv made per the README (`uv venv`) has no `pip` module in it.
   `cs update --check` looks and writes nothing.
2. The template refresh (step 1's tail, or a bare `cs update` when already
   current). Conflicted prose (`docs/`, `company/`): keep local for
   as-built files, `diff` when unsure. `settings.json` and the cron wrapper
   are applied regardless (local saved as `*.local-bak`) — diff them
   against the pre-update copy as static-collaudo evidence.
   `requirements.txt` and `manifest.toml` are clone-owned and never
   touched (`-v` reports them). A closing `! N file(s) on disk differ from
   the checksum template-manifest.json records` block names every stamped
   file the clone has hand-edited; each one becomes a conflict prompt at the
   next release that touches its template, so decide it now — move the edit
   into the kernel template, or accept the render.
4. Align the clone inventory (table above): `manifest.toml`,
   `ARCHITECTURE.md`, `active-context.md`. `template-manifest.json`
   init_data is `--pin`'s since `v0.29.0`; verify rather than edit it.
5. **Run the sweep** on the clone. Fix every LIVE mismatch now.
6. `cs whoami` proof call; re-collaudo per the tag's CHANGELOG tier.
   Restore each previously active analysis cron with `cs analysis install` and
   verify that its line matches the saved original. If the original is custom,
   restore that exact line. Leave previously disabled jobs disabled. Check that
   the analysis job can run after releasing the analysis lock and restore the
   operator's prior pause state. Apply the same restoration checks after verified
   rollback or recovery.
7. Commit by explicit path; after BOTH clones: update the CHANGELOG
   operational-pin marker in the kernel.
