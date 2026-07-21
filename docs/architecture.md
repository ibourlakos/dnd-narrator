# Architecture

Status: v1 stack decided (this ADR set). `api` skeleton (FastAPI + docker-compose runtime) and
the initial DB schema (`users`, `campaigns`, `sessions`, `chat_messages`) are implemented —
see [docs/architecture/context-schema.md](architecture/context-schema.md) for what's stored
and how it's injected into DM prompts. No chat/DM logic, RAG, or LLM integration exists yet —
see [ADR 0003](architecture/adr/0003-llm-integration-anthropic-direct.md) for how that
integration point is scoped for later.

## Component diagram

```
Player (browser)
      │  HTML + HTMX (SSE for streamed DM responses)
      ▼
┌─────────────────────────────┐
│  api  (FastAPI + Jinja2)     │
│  - chat UI rendering          │
│  - session orchestration      │
│  - prompt construction        │
│  - RAG retrieval              │
│  - LLMClient interface  ──────┼──► Anthropic API
└───────────────┬───────────────┘
                │
                ▼
┌─────────────────────────────┐
│  db  (Postgres + pgvector)    │
│  - campaigns / sessions       │
│  - NPCs / world-state          │
│  - chat history                 │
│  - SRD RAG corpus (vectors)     │
└─────────────────────────────┘
```

One Docker Compose stack, two services (`api`, `db`) — see
[ADR 0005](architecture/adr/0005-runtime-docker-compose.md).

## Module/service inventory

| Name | Lives in | Responsibility |
|---|---|---|
| `api` | `docker-compose.yml` service | FastAPI app: HTTP + SSE endpoints, Jinja2 templates |
| `LLMClient` | app code (Python interface) | Single point of contact with the LLM provider; one implementation (Anthropic) behind it |
| `db` | `docker-compose.yml` service | Postgres + `pgvector`: relational + vector storage |

This table is the grep target for the workflow's module/interface sub-gate — any rename
of these names must update this row in the same commit.

## ADRs

Architecture Decision Records use the [MADR](https://adr.github.io/madr/) format (lightweight
subset: Context, Decision Drivers, Considered Options, Decision Outcome, Consequences), stored
as plain files at `docs/architecture/adr/<NNNN>-<slug>.md` — no separate ADR tool. Once written,
an ADR is not edited to reflect a changed decision; a new ADR supersedes it instead.

| # | Title | Status |
|---|---|---|
| [0001](architecture/adr/0001-backend-framework-fastapi.md) | Backend framework — FastAPI | Accepted |
| [0002](architecture/adr/0002-frontend-jinja-htmx.md) | Frontend — server-rendered Jinja2 + HTMX | Accepted |
| [0003](architecture/adr/0003-llm-integration-anthropic-direct.md) | LLM integration — Anthropic SDK behind `LLMClient` | Accepted |
| [0004](architecture/adr/0004-persistence-postgres-pgvector.md) | Persistence — Postgres + `pgvector` | Accepted |
| [0005](architecture/adr/0005-runtime-docker-compose.md) | Runtime — single `docker-compose.yml` | Accepted |
