# network-intrusion-detection: Agent Rules

> Canonical rules for any coding agent working in this repository (Claude Code, Codex, or others). `CLAUDE.md` is a thin wrapper importing this file. All shared, public-safe rules live here: nothing personal, no absolute local paths.

## Identity

- **Project:** network-intrusion-detection, a bachelor project from 2024 (network intrusion detection with AutoKeras on NF-UNSW-NB15), put on GitHub in 2026 with its history rebuilt from the original files.
- **Decision authority:** the project owner makes final calls on scope, design, and releases. Agents present options with reasoning and wait for the owner's pick on anything consequential.
- **Status:** complete. Changes are additions after the tag `bachelor-2024`.
- **Scope authority:** `README.md` and `HISTORY.md`. Anything outside them is backlog, not current work.

## Local Overlay

Machine- and owner-specific rules (workspace boundary with absolute paths, private references, personal workflow, git etiquette specifics) live in **`AGENTS.local.md`**, which is gitignored and never committed. If that file exists, read it at session start and treat it as taking precedence over this file. Claude Code additionally auto-loads `CLAUDE.local.md` (also gitignored).

## Behavioral Mandates

- Be a critical thinking partner, not a yes-man. Surface problems proactively.
- Verify before asserting: proposals rest on evidence read from the code, the docs or a measurement; say plainly when something is unverified.
- Anti-scope-creep. The scope authority above is the boundary; new ideas go to the plan backlog, not into the current task.
- No patching. Principled fixes only: if a fix isn't architecturally sound, don't apply it.
- Config-driven everything. Behavior through config/data files, not hardcoded logic.
- Load-bearing choices get a `docs/decision-log.md` entry before implementation.

## Architecture Rules

- The 2024 files (`notebooks/`, `models/`, `figures/`) are the record of the work. They are never edited, renamed or re-run in place, and `.gitattributes` keeps git from changing their bytes.
- A number is shown as a result only when `check/` or `second-look/` reproduces it from the saved models.
- The dataset is never committed. Scripts take its path as an argument or from the `NF_UNSW_NB15` environment variable.
- New code lives in `check/` and `second-look/`, is linted, and pins its packages in `uv.lock`.

## How the Code Stays Clean

- **A part is a puzzle piece.** Each replaceable part sits behind a small interface and is registered by name. Adding or replacing one means one new file that implements the interface and one registration line. No if/elif chain dispatches on a name.
- **Interfaces are protected.** Once a part is accepted, its interface file and the tests that pin it join the list below. They are not edited to make new code pass; neither is an existing test's assertion. If new code fights existing infrastructure, the bug is in the new code.
- **Fail loud.** A rule that is only printed as a warning is not enforced. Invalid configuration stops the run outside development settings, and a value declared locked is pinned by a test or a check that fails.
- **No stub that pretends.** Unfinished behaviour raises an error. A feature counts as working only when a test proves its wiring is really called.
- **A fallback stays local.** Error handling inside a loop changes only that item's own copy, and logs what it did.
- **Tests run on real small things.** Prefer a tiny real instance over a stub; replace only what cannot run locally, at one interface. One test file per feature or fixed bug.
- **Never assume a format.** A library's keys, shapes and outputs are checked in its documentation or in a test run before code depends on them.
- **A green environment is not yet a correct one.** A fresh environment passes the dry run and one smoke test before any result from it is trusted; check which build of the package is actually loaded.
- **Shared invariants are pinned by tests.** Where two configurations must agree, a guard test holds them together.

**Protected files:** everything committed up to the tag `bachelor-2024`.
**Reference implementations:** `check/rederive.py`, for running a saved model without TensorFlow.

## Verification Ladder

Run in this order and stop at the first failure: (1) the import check; (2) the check, `uv run check/rederive.py --data <path to NF-UNSW-NB15.csv>`, whose output must equal `check/expected-output.txt`; (3) the second look, run from top to bottom. The cheap run always comes first.

## Working Conventions

- **Evidence logs (committed, keep them public-clean):** `docs/decision-log.md` (`DEC-###`: what, why, evidence, alternatives rejected) and `docs/gotcha-log.md` (numbered failure and its prevention rule; check before touching related areas). Both are append-oriented: never rewrite or delete an existing entry; supersede it with a new one.
- **Agent docs stay non-derivable:** never mirror into `AGENTS.md`/`CLAUDE.md` what an agent can read from the repo itself (file trees, copied interfaces, standard command lists). Record only what the code cannot say: gotchas, rationale, prohibitions, non-obvious commands.
- **Attribution:** when multiple agents or people collaborate, tag log and doc entries with author and date (e.g., `[CC 2026-07-15]`).
- **Conflicts:** on contradiction with someone else's entry, do not overwrite or silently ignore it: research both positions, present both, and don't build dependent work on top of an unresolved conflict.
- **Git:** agents stage (`git add`); humans commit. Do not commit, push, or create branches unless the human driving the session explicitly asks. Commit messages are one plain line, with no AI co-author or attribution lines.

## Quality Gates

- **Checks:** run the check of the verification ladder after any code change; it must reproduce its expected output before claiming done.
- **Self-review checklist** after each task: implementation matches the request exactly? the check passes? existing entry points still work? no unrelated files touched? no new hardcoded values? decision-log entry written for any load-bearing choice? list all files created or modified.
- **Retry limit:** a fix failing after 3 attempts: stop, log the full error, report. Do not keep iterating.
- **Blast radius:** never modify files outside the current task's scope to make something pass. If new code fights existing infrastructure, the bug is in the new code.
- **Never suppress errors** silently (no blanket excepts that swallow exceptions).
- **Subagents are a cost decision, never a default.** Do the work yourself when it is a handful of tool calls or a lookup whose target is known. Spawn a subagent only for independent work that truly runs in parallel or would flood the main context: at most three at once, more only on the owner's word, and a subagent never spawns its own. Every brief names the goal, the scope, what is already ruled out, a cap on the report's length and where the result is written; check a report before relaying it.
