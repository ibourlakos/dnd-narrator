# 0005: Runtime — single `docker-compose.yml`, local dev only

## Status

Accepted

## Context and problem statement

v1 needs to run without installing infra directly on the host, but has no hosting/deployment
target yet — it's local-dev-only for now. What's the runtime shape for v1?

## Decision drivers

- No local infra installs — everything containerized.
- No hosting/multiplayer-deployment decision has been made yet; don't design for it
  prematurely.

## Considered options

- **Single `docker-compose.yml`, two services (`api`, `db`)** — matches "local dev, Docker
  everything, no hosting yet" exactly; nothing beyond `docker compose up` is needed.
- **Container orchestration (Kubernetes, etc.) or a hosted deployment target now** — rejected
  as premature: no multiplayer-hosted or public-deployment decision has been made, so this
  would be infra built for a requirement that doesn't exist yet.

## Decision outcome

Chosen option: **one `docker-compose.yml`** with `api` (FastAPI + Jinja2/HTMX, see
[0001](0001-backend-framework-fastapi.md) and [0002](0002-frontend-jinja-htmx.md)) and `db`
(Postgres + `pgvector`, see [0004](0004-persistence-postgres-pgvector.md)).

### Consequences

- Good: `docker compose up` is the entire dev-environment setup story.
- Good: no hosting/deployment work is done before it's actually needed.
- Bad: none of this addresses multiplayer-hosted deployment — revisit this ADR (don't edit it
  in place) if/when that becomes a real target.
