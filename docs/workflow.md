# Dev Workflow

The sequence we follow for every change — from first idea to merged commit — adapted for a
solo/small-team, Python-based, AI-assisted project that tracks work in **GitHub Issues /
Projects** rather than local issue files.

This document is derived from a battle-tested Elixir/Phoenix workflow and refined for:
GitHub-native project management (Issues, Projects v2, PRs, Actions) and AI-assisted
development (Claude Code skills, subagents, MCP).

---

## Overview

```
[A] Discovery:  Exploring → Settling → Triage ─────────────────────────────► GitHub Issues
[B] Feature:    Issue ──────────────────────► Branch → Red → Green → Refactor → Verify → PR → Merge
[C] Bugfix:     Issue (bug) ────────────────► Branch → Red (reproduce) → Green → Verify → PR → Merge
[D] Hotfix:                                                              Verify → PR/Direct → Merge
[E] Work Package: Triage batch ──────────────► GitHub Project board → pick next issue → repeat B/C
[F] Escalation: discovery Issue → too broad → back to Exploring → defer Issue → enter [A]
[G] Docs:       (fix) Verify → Commit   |   (refactor) Branch → Edit → Verify → PR → Merge
```

| Path | When to use |
|---|---|
| **[A] Discovery** | Design space is fuzzy — you cannot write acceptance criteria yet |
| **[B] Feature** | New behaviour; issue exists with acceptance criteria |
| **[C] Bugfix** | Reproducible defect; needs a regression test to prove and prevent recurrence |
| **[D] Hotfix** | Caught at smoke test; ≤ 1 file; no behaviour change; no new test needed |
| **[E] Work Package** | Many issues extracted from settled discovery items; need ordering + dependency tracking across phases |
| **[F] Escalation** | A `discovery` issue turns out too broad to produce ACs directly; demote it back to Exploring |
| **[G] Docs** | Documentation-only change: prose corrections, reorganisation, link updates — no code touched |

**The gate between Bugfix and Hotfix is the regression test.** If you need a test to prove the fix holds — Bugfix. If the only proof is "the app boots and the action works" — Hotfix.

The decision gates (Legal, Architecture, Discovery, Context/Prompt Schema) apply to paths A, B, and C. A Hotfix is by definition too small to trigger them.

**Path vs. Status — two different axes, don't conflate them:**

- **Path (A–G)** is *what type of work an item is* — the same classification as the
  `type:feature`/`type:bug`/`type:discovery`/`type:hotfix`/`type:docs` issue labels, fixed
  for its whole life. "This is a Bugfix" doesn't change. It is not a release or deploy state.
- **Status** is *where an item currently sits on the Project board* (see [Board
  shape](#board-shape)), and moves constantly: `Exploring → Settling → Backlog → Ready →
  In Progress → In Review → Done`.

They don't map 1:1. A Feature-path item passes through five statuses (`Backlog` → `Done`); a
Discovery-path item only ever sees `Exploring`/`Settling`. Hotfix and Docs-fix items often
skip the board entirely — no issue, no status. Work Package and Escalation aren't things an
item passes through at all; they're operations *on* the board (grouping issues, demoting an
item back to `Exploring`). Don't try to derive Status values from the path table above —
they answer different questions ("what kind of change is this" vs. "how far along is it").

---

## Where things live (GitHub-native, not local files)

| Concept | Lives in |
|---|---|
| Issues (feature, bug, discovery, hotfix follow-up) | **GitHub Issues**, one label per type: `type:feature`, `type:bug`, `type:discovery`, `type:hotfix`, `type:docs` |
| Acceptance criteria | Issue body, as GitHub task-list checkboxes (`- [ ]`) — these drive the tests |
| Sequencing / dependencies across issues | **GitHub Projects (v2)** board, one row per issue, custom fields for `Phase` and `Blocked by` |
| Brainstorming / exploration | **GitHub Projects (v2) draft issues**, `Status: Exploring` → `Status: Settling` on the same board (see [Discovery path](#a-discovery-path)) — no local file, no separate board |
| Architecture decisions | `docs/architecture.md` + `docs/architecture/adr/<NNNN>-<slug>.md` (lightweight ADRs) |
| Context / prompt schema registry | `docs/architecture/context-schema.md` |
| Branch naming, commit conventions | [docs/git-policy.md](git-policy.md) |
| Legal / license policy | `docs/legal.md` (created on first Legal gate trigger) |
| Testing policy | `docs/testing.md` (created once the stack is chosen) |

Rationale: GitHub Issues/Projects give you search, labels, milestones, linked PRs, and
automation for free — no reason to hand-roll that in `docs/issues/*.md` the way a purely
local-first repo might. Brainstorming lives on the same Project board as everything else,
as draft issues, rather than a second board or a local file — one place to look for "what's
in flight," and draft issues convert to real issues in place once they're crisp enough.

---

## [A] Discovery path

Use a draft issue on the Project board when the problem is too wide or ambiguous to scope
into a real issue yet. No local file, no separate board — it lives on the same board as
everything else, just in an earlier status.

| Step | Action | Commit |
|---|---|---|
| **Open** | Add a draft issue to the Project board, `Status: Exploring`. Title is the open question; body accumulates notes | *(no commit — state lives on the board)* |
| **Explore** | Use an AI assistant (Explore/Plan subagents, web search) to pressure-test ideas in the draft issue body before they harden into real issues | *(no commit)* |
| **Settle** | Move `Status: Settling` once every open question in the body resolves to a **decision** or an **explicit deferral** (with reason) | *(no commit)* |
| **Triage** | Each decision becomes one or more real **GitHub Issues** (`gh issue create`, or convert the draft directly if it maps 1:1), tagged with type + phase labels, `Status: Backlog` | *(none — the issue creation is the record)* |
| **Close** | Once all extracted issues are closed or deferred, delete the draft issue from the board | *(none)* |

**Gate before Settling → Triage:** No open question without a decision or explicit deferral.

**Gate before Close:** All extracted issues are closed or deferred on GitHub.

---

## [B] Feature path

### Issue phase

Open a GitHub Issue via `gh issue create` (or the web UI). Use the **Feature** issue template
(`.github/ISSUE_TEMPLATE/feature.md`). Write acceptance criteria as a task list — these drive
the tests. Add it to the Project board.

For anything non-trivial, use **plan mode** (or the `Plan` subagent) to align on approach
*before* branching — this is cheaper than discovering the wrong design mid-Green-phase.

### Branch phase

```bash
git checkout -b feat/<short-name>
```

Never commit directly to `main`. Branch naming in [docs/git-policy.md](git-policy.md).

### Red phase — write tests first

Write failing tests *before* any production code. Start at the lowest applicable layer:

| Change touches… | Start at |
|---|---|
| Pure domain logic (rules engine, world-state transforms, prompt builders, parsers) | Layer 1 — unit tests |
| Service/API layer (session management, persistence, LLM/RAG client calls) | Layer 2 — integration tests |
| Frontend chat UI, SPA wiring, streaming rendering | Layer 3 — component/e2e tests |

Name tests by behaviour, not implementation. Acceptance criteria should map 1-to-1 to test
descriptions.

**Output:** the test suite is red.

### Green phase — implement

Write the minimum code to make the failing tests pass. No gold-plating, no surrounding
cleanup. New migrations/schema changes go before the code that needs them. New dependencies
go through the legal gate first.

**Output:** the test suite is green. All existing tests still pass.

### Refactor phase

Improve the code without changing behaviour. Tests stay green throughout. Significant
refactors get their own commit. Optionally run `/simplify` for a reuse/efficiency pass.

### Verify phase

Run the project's precommit check (lint + type-check + tests — exact command TBD until the
stack is chosen; document it in `docs/testing.md` once decided). Fix every failure.

For anything touching a decision gate (architecture, context/prompt schema, security-sensitive
code), also run `/code-review` (or `/code-review ultra` for higher-stakes changes) before
opening the PR.

### PR & Merge phase

```bash
git push -u origin feat/<short-name>
gh pr create --title "feat(scope): description" --body "Closes #N"
```

- CI (GitHub Actions) must be green before merge.
- Solo work still benefits from an AI review pass (`/code-review`) as the "second pair of
  eyes" in place of a human reviewer.
- Merge (prefer squash merge to keep `main` history to one commit per issue), then confirm
  the linked issue auto-closed. If it didn't auto-close, close it manually and note why.

---

## [C] Bugfix path

Identical to Feature with two differences:

1. **Issue:** Use the **Bug** issue template, label `type:bug`. Acceptance criteria must
   include reproduction steps.
2. **Red phase:** Write a test that *reproduces the bug* before touching fix code. A test
   that passes before the fix is not a regression test — keep digging.

**Branch:** `fix/<short-name>`. **Commit / PR title prefix:** `fix(scope): …  Fixes #N.`

---

## [D] Hotfix path

**Trigger:** All of the following must be true:
- ≤ 1 file changed
- No behaviour change to core logic
- No new test needed — proof is "the app works"

If any criterion fails, use Bugfix instead.

1. Fix in place on the current branch (or `main` if between features, if branch protection
   allows; otherwise a tiny PR is fine too).
2. Run the precommit check — hard stop if red.
3. `git commit -m "fix(scope): description"` (or a fast-tracked PR if `main` is protected).
4. *Optional:* If the root cause could recur, open a `type:bug` issue after the commit to
   track a durable prevention measure.

---

## Context usage gate

**When:** Before starting any new flow stage (picking a new issue, opening a new draft issue
on the board, or beginning a new work package cycle) in an AI-assisted coding session.

Check all three signals before proceeding:

| Signal | Where to check | Stop if… |
|---|---|---|
| **Session context size** | `/cost` or the token counter in the Claude Code UI | Context window is ≥ 60% full |
| **Per-message token cost** | `/cost` after the last tool-heavy turn | A single turn exceeded ~50k tokens |
| **Account usage** | Anthropic Console → Usage | Monthly spend is near plan limit or a daily spike is visible |

If any signal is elevated:
- **Do not start a new stage unilaterally.**
- Report the current state for each signal.
- Wait for explicit approval before proceeding.

This prevents truncated implementations that span a context boundary and leave the codebase
in a half-finished state. A new session starts cold with full context (via memory + CLAUDE.md);
partial work mid-issue does not.

---

## Decision gates

Apply to paths A, B, C only.

### Legal gate

**Trigger:** Adding any asset, data file, or Python package dependency.
**Action:** Verify license against [docs/legal.md](legal.md) (e.g. `pip-licenses` output).
Unresolved legal is a blocker. D&D 5e SRD content specifically must be checked against
Wizards of the Coast's Open Gaming License / Creative Commons terms before inclusion.

### Architecture gate

**Trigger:** Modifies a shared interface, spans more than two modules, or affects the
chat/DM pipeline end-to-end (frontend ↔ API ↔ LLM ↔ persistence).
**Action:** Discuss and update `docs/architecture.md` (and add an ADR under
`docs/architecture/adr/` for any decision with lasting consequences) before writing any code.

**Data gate:** Any schema/migration in this branch must leave a full reset-and-reseed cycle
exiting 0 before the Verify phase begins. Review dev seed/fixture data: any new table,
column, or campaign/session field that should carry representative dev data must be
populated — a silent omission won't crash the reset but will leave the dev DB semantically
stale.

**Module/interface sub-gate:** Any change that moves, renames, or introduces a module or
service listed by name in `docs/architecture.md` must update that file in the **same
commit**. After making the code change, grep for the old name before committing:

```bash
grep -r "OldModuleName" docs/
```

Zero hits (or only correctly updated occurrences) is the gate condition.

### Context / prompt schema gate

**Trigger:** Adding or changing the shape of anything the DM's context pipeline depends on —
world-state/session-memory schema, character sheet schema, RAG document/chunking schema, or
any prompt template that materially shapes DM behaviour (system prompt, tool definitions,
retrieval query construction).

**Action:** Treat this as a contract change, not a local edit:
1. Confirm whether the change is additive/backward-compatible for existing saved sessions,
   or requires a migration path for in-flight campaigns.
2. Version the schema/template (even an informal `v2` marker in the file is enough at this
   project's stage).
3. Update the registry in `docs/architecture/context-schema.md` describing what's stored,
   why, and how it's retrieved/injected into prompts.
4. If the change affects prompt *quality* rather than *shape* (wording tweaks, few-shot
   examples), a quick before/after transcript comparison is enough evidence — no need for
   the full gate.

This gate exists because context/prompt regressions are silent: the app still runs, it just
narrates worse or forgets things, which is much harder to catch than a failing test.

### Discovery gate

**Trigger:** A question that requires prototyping, research, or external input to answer.
**Action:** Open a `type:discovery` GitHub Issue. Do not proceed until the question is
answered.

**Escalation (path [F]):** If working a discovery issue reveals it is too broad to produce
crisp ACs directly, demote it back to Exploring (path [A]): add a draft issue on the board
(`Status: Exploring`), defer the original discovery issue with `Deferred because: demoted to
draft #N`, and let the draft's extracted issues replace it. The discovery issue may be closed
once the draft is settled and its replacement issues are open.

### Up-to-date docs gate

**Trigger:** Any incoming updates that have affected the architecture, the data model, the
context/prompt schema, or testing policy.
**Action:** Read `docs/architecture.md`, `docs/architecture/context-schema.md`, and
`docs/testing.md` and update them.

---

## [E] Work Package subflow (GitHub Projects)

A work package is a themed cluster of GitHub Issues, tracked as a **GitHub Project (v2)**
board rather than a local file. The board sits *above* the per-issue workflow — it tells you
which issue to pick up next and what it depends on.

**Board:** [github.com/users/ibourlakos/projects/2](https://github.com/users/ibourlakos/projects/2)

### Board shape

- **Status field:** `Exploring → Settling → Backlog → Ready → In Progress → In Review → Done`
  — `Exploring`/`Settling` hold draft issues (path [A], no repo issue yet); everything from
  `Backlog` on is a real GitHub Issue. One board, one Status field, no separate brainstorming
  board.
- **Custom fields:** `Phase` (data / logic / UI), `Blocked by` (issue link), `Package` (theme,
  e.g. "Chat UI", "World-state & persistence", "RAG pipeline")
- **Automation:** new issues auto-added to the board (GitHub's built-in workflow); status
  auto-advances on PR open/merge.

### Creation

**Trigger:** A draft-issue triage batch produces ≥ 3 new issues at once, OR you need to reason
about ordering across several unrelated tracks.

**Before grouping:** audit which discovery/gating issues have closed since the last pass.
Each closed discovery may have derived new implementation issues — those are candidates for
a new `Package` value.

**Ordering within each package — data layer before presentation:**

1. Schema / persistence changes
2. Service logic / LLM & retrieval integration
3. Frontend chat UI wiring

**Cross-package gates:** if issue X in one package blocks issue Y in another, set the
`Blocked by` field on Y and reflect it in the issue body too, so it's visible off-board.

**Cross-cutting threads:** issues with no clear phase home (standalone bugs, deferred
discoveries, independent tooling/CI items) get `Package: Cross-cutting` rather than forcing
them into a themed package.

### Maintenance

**Trigger:** a gating discovery closes, a batch of issues closes, or new issues are derived
from a settled discovery.

1. Move completed issues' status to `Done` (mostly automatic on PR merge).
2. **Disassemble stale blocks.** If an issue's `Blocked by` field points at a now-closed
   issue, clear it and move status to `Ready`.
3. **Add new packages for derived issues** — set their `Package` field, apply data-layer-first
   ordering.
4. Periodically re-check the board for issues with no recent activity and no clear blocker —
   these are candidates for re-scoping or closing as stale.

### Key invariants

| Rule | Why |
|---|---|
| Data layer before presentation within a package | Avoids half-wired features mid-branch |
| Blocking dependencies before dependees across packages | Prevents starting work that immediately stalls |
| Do not resolve discovery issues upfront | Decisions go stale; resolve a gate just before you need it |
| Blocked items stay `Blocked by` until the gate closes | Keeps the active front unambiguous on the board |
| Disassemble and reassign on every maintenance pass | Prevents zombie "blocked by X" state after X is already closed |

---

## [F] Escalation path

**Trigger:** A `type:discovery` issue turns out too broad to produce crisp acceptance
criteria directly.

1. Add a draft issue to the Project board, `Status: Exploring` (path [A]).
2. Defer the original discovery issue: `Deferred because: demoted to draft #N`.
3. Work the draft to settlement (`Status: Settling`); extract replacement issues.
4. Close the original discovery issue once the draft is settled and replacement issues
   are open.

Full detail is in the [Discovery gate](#discovery-gate) section above.

---

## [G] Docs path

Documentation-only changes: no code is touched, no tests needed, no precommit run required.

Two sub-tracks based on structural impact:

### Docs fix (correction, clarification, minor addition)

**Trigger:** All of the following must be true:
- No file is moved or renamed
- No cross-document links are added or changed
- ≤ a few lines changed

1. Edit in place on the current branch.
2. Read the changed file back and confirm the edit looks right.
3. `git commit -m "docs(scope): description"`

### Docs refactor (reorganisation, moves, new sections)

**Trigger:** Any of the following:
- A file is moved or renamed
- A cross-document link path changes
- A new index/TOC entry is added

1. **Branch:** `git checkout -b docs/<short-name>`
2. **Edit:** Make all structural changes (copy → fix internal links → delete original, or
   add/restructure sections).
3. **Verify — stale reference check:**
   - For every old path or filename: `grep -r "<old-path>" docs/` — must return zero hits
     (or only correctly updated occurrences).
   - Spot-check every TOC/index file that links to the changed content (typically
     `docs/architecture.md`, `CLAUDE.md`).
   - Confirm any GitHub Issues that referenced the old path now reference the new path.
4. Open a PR (`gh pr create`), no issue close step unless the change was specifically
   requested by an open issue.

**Commit/PR prefix:** `docs(scope): …`
**No issue required** for routine maintenance. Open one only if the work is large enough to
need acceptance criteria tracked separately.

---

## AI-assisted execution notes

These are the practices this project uses on top of the path/gate structure above, specific
to working with an AI coding assistant (Claude Code) day to day:

- **Research before writing code.** Use the `Explore` subagent for "where is X" / "how does Y
  work" questions in an unfamiliar part of the codebase, rather than grepping manually turn
  by turn.
- **Plan before Green on anything non-trivial.** Enter plan mode for features that touch a
  decision gate, so the approach is agreed before the Red/Green cycle starts.
- **Review before merge.** `/code-review` is the default second pair of eyes for every PR;
  `/code-review ultra` for changes touching the context/prompt schema gate, auth, or
  persistence.
- **GitHub via `gh` / MCP, not the web UI, by default** — keeps issue/PR management inside
  the same agentic loop as the code change, and keeps a record of *why* an issue was
  opened/closed in the conversation, not just the GitHub audit log.
- **CLAUDE.md is the static contract; memory is the adaptive layer.** CLAUDE.md holds
  durable, stack-level facts (commands, layout, conventions). The assistant's persistent
  memory holds preferences, in-flight project context, and lessons from past sessions —
  don't duplicate one into the other.

---

## Quick reference

| Path | Entry | Key gate | Commit/PR prefix |
|---|---|---|---|
| Discovery | Draft issue (`Status: Exploring`) | All questions settled or deferred | *(none — issue creation is the record)* |
| Feature | GitHub Issue with acceptance criteria | Legal / Architecture / Context-schema / Discovery | `feat(scope): …` |
| Bugfix | Bug issue with reproduction steps | Failing regression test before fix | `fix(scope): …` |
| Hotfix | Smoke test observation | Precommit exits 0 | `fix(scope): …` |
| Docs fix | Correction in place | Read-back confirms edit | `docs(scope): …` |
| Docs refactor | Structural move or rename | Stale-ref grep returns zero hits | `docs(scope): …` |

| Phase (Feature/Bugfix) | Done when |
|---|---|
| Issue | Acceptance criteria written on the GitHub Issue |
| Branch | Branch exists |
| Red | Test suite fails for the right reason |
| Green | Test suite passes, existing tests still pass |
| Refactor | Still passing, code is clean |
| Verify | Precommit exits 0; `/code-review` run if gated |
| PR & Merge | CI green, PR merged, linked issue closed |
