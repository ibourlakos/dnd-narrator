# Context / Prompt Schema Registry — v1

Registry of anything the DM's context pipeline depends on: what's stored, why, and how it's
retrieved/injected into prompts. See the [Context / prompt schema
gate](../workflow.md#context--prompt-schema-gate) for when this file must be updated.

## What's stored (v1)

- `chat_messages`: `session_id`, `role` (`'user'` | `'dm'`), `content`, `seq` (ordering),
  `created_at` (display only — see note below)
- `role` is a plain string with a `CHECK` constraint, not a native Postgres `ENUM`. Native
  enum types are a known Alembic/transaction pain point (`ALTER TYPE ... ADD VALUE` can't run
  inside a transaction on older Postgres); a `CHECK` gets the same integrity guarantee with a
  trivial migration to extend the vocabulary later.

## Ordering note

`chat_messages.seq` (a `BIGINT IDENTITY` column) is the real ordering guarantee, not
`created_at`. Postgres's default `now()` returns transaction-start time, so rows inserted in
the same transaction (e.g. the dev seed script) get identical `created_at` values — sorting by
timestamp alone would produce an arbitrary order. `created_at` uses `clock_timestamp()`
instead (which does advance per-statement) and is kept for display purposes only; always sort
by `seq` for anything that needs a correct message order.

## Explicit v1 gaps — not stored yet

Each of these needs its own future issue and its own pass through this gate before it lands:

- Structured character sheets
- NPC / world-state memory
- RAG / SRD retrieval corpus (the `vector` extension is enabled per [ADR
  0004](0004-persistence-postgres-pgvector.md) but no vector-bearing table exists yet)

## How it's retrieved / injected into DM prompts

**v1 plan** (injection code itself lands in a later issue, not this one): naive full-history
replay — load all `chat_messages` for the session ordered by `seq` ascending, map `role` to
the Anthropic message role (`user` → `user`, `dm` → `assistant`), pass the full list to
`LLMClient`. No summarization or windowing.

**Known v1 limitation:** no context-length management strategy. This will need revisiting
once sessions get long enough to approach the model's context window — tracked as a follow-up,
not solved here.

## Naming note

`sessions` here means a D&D game session (a campaign is played across multiple sessions), not
an HTTP/auth session. No auth-session table exists or is currently planned — flagged here in
case that ever changes, to avoid a naming collision.

## Versioning

This is v1. Any future change to `chat_messages`' shape, the `role` vocabulary, or the
retrieval/injection strategy must bump this version and state whether it's additive
(backward-compatible for existing saved campaigns) or requires a migration path for in-flight
campaigns, per the [Context / prompt schema gate](../workflow.md#context--prompt-schema-gate).
