# 0004: Persistence — single Postgres container with `pgvector`

## Status

Accepted

## Context and problem statement

The app needs durable storage for relational data (campaigns, sessions, NPCs, chat history)
and vector search over a RAG corpus (D&D 5e SRD content, small and static). Runtime target for
v1 is local dev, everything in Docker, no separate infra installed on the host. What datastore
covers both needs?

## Decision drivers

- Everything runs in Docker for v1; fewer services is simpler to run and reason about.
- The RAG/vector-search pattern is itself something the project wants to practice
  realistically (goal 3), not stub out.
- Avoid a datastore choice that would need to be replaced (not just extended) once multiplayer
  or hosting needs appear.

## Considered options

- **SQLite** — zero extra container, simplest possible setup for a single-operator local app.
  Rejected because it doesn't cover vector search on its own, and switching datastores later
  (once multiplayer/RAG land) is exactly the rework the Architecture gate exists to avoid;
  one Postgres container isn't meaningfully more setup than SQLite in a Docker-everything
  world.
- **Postgres + `pgvector` extension** — one container, one connection, covers both relational
  and vector data. A common production pattern, not a toy one, so it's representative
  practice for goal 3.
- **Postgres + separate vector DB (Chroma/Qdrant)** — rejected: a second service for a corpus
  that's small (SRD text) and static is unnecessary complexity with no offsetting benefit at
  this scale.

## Decision outcome

Chosen option: **Postgres with `pgvector`**, single container (`db` service in
`docker-compose.yml`), covering both relational and vector data.

### Consequences

- Good: one datastore, one container, one migration story for both relational and vector data.
- Good: `pgvector` is a realistic pattern to practice, transferable beyond this project.
- Bad: slightly more setup than SQLite for a still-single-operator, local-only v1 — accepted
  as a hedge against a near-term rework once multiplayer/hosting is decided.
