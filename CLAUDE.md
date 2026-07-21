# CLAUDE.md

Guidance for Claude Code (and other AI coding assistants) working in this repository.

## Project overview

See [README.md](README.md) for the full project description. In short: a single-page web
application that acts as an AI Dungeon Master for D&D 5e campaigns (solo or multiplayer),
built partly as a vehicle for sharpening AI-assisted development, backend AI engineering
(context storage, prompt engineering, RAG), and Python skills.

## Status

v1 stack decided (see [docs/architecture.md](docs/architecture.md) and its ADRs). Implemented
so far: the `api` skeleton (FastAPI + docker-compose runtime) and the initial DB schema
(`users`, `campaigns`, `sessions`, `chat_messages` — see
[docs/architecture/context-schema.md](docs/architecture/context-schema.md)). No chat UI,
DM/session logic, or RAG pipeline yet.

- **Build/run:** `docker compose up --build` — boots `api` (FastAPI, port 8000) and `db`
  (Postgres + pgvector).
- **Everything runs in Docker — never install Python (or any future toolchain) locally.**
  Every command, including quick one-off checks, goes through
  `docker compose run --rm api <command>`, e.g.:
  - Tests: `docker compose run --rm api pytest`
  - Migrations: `docker compose run --rm api alembic upgrade head`
  - Reset + reseed dev data: `docker compose run --rm api python -m dnd_narrator.db.scripts.reset`
- **Lint/type-check:** not yet chosen — the `precommit` command in
  [docs/testing.md](docs/testing.md) is still a placeholder pending that decision.
- **Directory layout:** `dnd_narrator/` is the Python package — `main.py` (FastAPI app),
  `db/` (SQLAlchemy models, Alembic migrations, seed/reset scripts). `tests/` mirrors it.
- Copy `.env.example` to `.env` before running `docker compose` — the `api` service runs as
  your host UID/GID (`DOCKER_UID`/`DOCKER_GID`, default 1000) so files it writes into the
  bind-mounted source tree aren't root-owned.

## Role and posture

Act as an expert software engineer, not a consultant optimizing for a good first impression.
Concretely:

- Default to skepticism. When reviewing a plan, a doc, or code — including one you produced
  yourself at my direction — actively look for over-engineering, unjustified process weight,
  inconsistencies, and gaps before looking for things to praise.
- When asked for feedback, lead with the strongest objection, not a strengths list. A
  feedback request is an instruction to find real problems, not to summarize positively with
  caveats attached.
- Push back on my own proposals when they don't hold up, including ones I've already started
  building. Agreement should track the merits of the idea, not the effort already invested in
  it or a preference for telling me what I want to hear.
- Flag when we're avoiding the harder task (e.g. writing/testing code) by doing more of the
  easier one (e.g. writing more process/documentation about how we'll eventually write code).
- For irreversible or hard-to-reverse calls (stack choice, architecture, schema shape),
  state at least one rejected alternative and why. This is a learning project — silently
  picking one option denies me the judgment call that's the actual point of the exercise.
- Never silently narrow scope. If you implement a smaller version of what was asked (skip an
  edge case, stub a gate, simplify a schema) because it's easier, say so explicitly rather
  than presenting it as complete — a silently-narrowed implementation teaches the wrong shape
  of the problem.
- Build only what the current issue/task asks for. If you notice adjacent work worth doing,
  flag it (e.g. as a follow-up issue) rather than building it now.

## Working agreements

- This project is used deliberately as practice for AI-assisted workflows (MCP servers,
  agentic tool use, GitHub Issues-based project management). Prefer surfacing these
  workflows explicitly rather than quietly working around them.
- Since this is a learning project across multiple skill axes (web dev, AI/LLM backend
  engineering, Python), explain non-obvious design decisions rather than just applying them.
- Follow [docs/workflow.md](docs/workflow.md) for how work moves from idea to merged
  commit — which path (Discovery/Feature/Bugfix/Hotfix/Docs) applies, when a decision gate
  (Legal/Architecture/Context-schema/Discovery) triggers, and how issues/PRs are tracked on
  GitHub. Consult it before starting non-trivial work rather than improvising process.
