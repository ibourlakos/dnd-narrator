# 0001: Backend framework — FastAPI

## Status

Accepted

## Context and problem statement

The project needs a Python API/service layer (Python is non-negotiable per the project's
goals — see [README.md](../../../README.md) and [CLAUDE.md](../../../CLAUDE.md)). That layer
owns session orchestration, prompt construction, RAG retrieval, and persistence access, and
must stream LLM responses to the chat UI. Which Python web framework should it use?

## Decision drivers

- Streaming LLM output (SSE) is a core interaction, not an edge case — async support matters.
- Validation of session/world-state/campaign schemas as they take shape.
- Priority for v1 is a working end-to-end app quickly, not framework depth for its own sake.

## Considered options

- **FastAPI** — async-native, Pydantic request/response validation built in, minimal
  boilerplate for JSON + SSE endpoints.
- **Flask** — simple, well-known, huge ecosystem, but no native async; streaming and
  validation would be hand-rolled or bolted on via extensions.
- **Django** — batteries-included (ORM, admin, auth), but that machinery is overkill at this
  project's scope and its async story is still bolted onto a sync-first core.

## Decision outcome

Chosen option: **FastAPI**, because async support and built-in validation directly serve the
two decision drivers (streaming, schema validation) without extra dependencies, and its
minimal footprint fits the "working app first" priority better than Django's batteries.

### Consequences

- Good: streaming endpoints and request/response validation are idiomatic, not bolted on.
- Good: Pydantic models double as a natural place to version session/context schemas later.
- Bad: smaller batteries-included surface than Django — auth, admin, migrations tooling will
  need to be chosen separately as the app grows.
