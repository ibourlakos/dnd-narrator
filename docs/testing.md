# Testing Policy

Status: stack chosen (see [docs/architecture.md](architecture.md)); Layers 1 and 2 filled in.
Layer 3 and the full `precommit` command are still placeholders — fill in as their own
triggers land (frontend code, and a lint/type-check tool choice, respectively).

Per the workflow's [Red/Green/Refactor phases](workflow.md#red-phase--write-tests-first):

- **Layer 1** (pure domain logic): **pytest**, same as Layer 2 — no separate framework needed
  since it's the same language and toolchain, just plain functions/objects with no DB or
  network involved. No domain logic exists yet (rules engine, world-state transforms, prompt
  builders, parsers), so no test files exist under this layer yet either — this just states
  the framework ahead of the first one landing.
- **Layer 2** (service/API layer): **pytest**, run against a real Postgres — no mocking of the
  database. This project explicitly avoids mock/prod divergence risk for anything DB-shaped.
  - `TEST_DATABASE_URL` points at a separate `dnd_narrator_test` database, created once via
    `db/init/001-create-test-db.sql` on the `db` container's first boot (keeps test isolation
    without a second container).
  - `tests/conftest.py` provides two fixtures: a session-scoped `engine` that runs Alembic
    migrations once against the test database, and a function-scoped `db_session` that wraps
    each test in an outer transaction (with a SAVEPOINT restarted after any internal
    rollback/commit) and rolls it back afterwards — so tests share one migrated schema but
    never see each other's writes.
  - Run via `docker compose run --rm api pytest` — in-container, matching the runtime
    environment rather than a separate host Python install.
  - LLM/RAG call mocking strategy: not yet decided — no LLM-calling code exists yet
    (`LLMClient` per [ADR 0003](architecture/adr/0003-llm-integration-anthropic-direct.md) is
    still unimplemented).
- **Layer 3** (frontend chat UI): not yet chosen — no frontend code exists yet.
- The exact `precommit` command: not yet defined — no lint/type-check tool has been chosen.
  `docker compose run --rm api pytest` is the whole test story for now.
