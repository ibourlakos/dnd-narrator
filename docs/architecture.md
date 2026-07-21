# Architecture

Status: placeholder — no stack or module boundaries chosen yet. This file becomes the source
of truth once the Architecture gate in [docs/workflow.md](workflow.md#architecture-gate) is
first triggered.

Expected shape once populated:

- High-level component diagram: frontend chat SPA ↔ API/service layer ↔ LLM provider ↔
  persistence (world-state, campaign/session data)
- Module/service inventory (named, so the workflow's module/interface sub-gate has something
  to grep against)
- Links out to `docs/architecture/adr/` for individual decisions and
  `docs/architecture/context-schema.md` for the prompt/context contract

## ADRs

Lightweight Architecture Decision Records live in `docs/architecture/adr/<NNNN>-<slug>.md`,
one per consequential decision. None yet.
