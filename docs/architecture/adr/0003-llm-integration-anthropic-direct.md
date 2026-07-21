# 0003: LLM integration — Anthropic SDK directly, behind an internal `LLMClient` interface

## Status

Accepted

## Context and problem statement

The project's stated goals include practicing backend AI engineering — context storage,
prompt engineering, and RAG — hands-on, not through a framework that abstracts those parts
away ([README.md](../../../README.md)). At the same time, "bring your own LLM" (a player
attaching their own provider/API key per campaign) is a plausible future direction if the app
is ever used beyond a single operator — tracked as a draft idea on the
[GitHub Project board](https://github.com/users/ibourlakos/projects/2), not decided now. How
should the app talk to an LLM today without foreclosing that later?

## Decision drivers

- Goal 3 requires hand-building prompt assembly and retrieval logic, not delegating it to a
  framework.
- No second LLM provider need exists yet — v1 targets local-dev-only, single operator.
- Provider-specific calls should not be sprinkled through the app, in case a second consumer
  (a second provider, or per-campaign player-supplied keys) appears later.

## Considered options

- **Direct Anthropic SDK calls, no interface** — simplest, but couples the app to Anthropic's
  client shape everywhere it calls the LLM.
- **Direct Anthropic SDK behind a thin internal `LLMClient` interface** (`generate`/`stream`
  methods; model name and API key from env config) — same directness and learning value, but
  isolates provider-specific code to one implementation.
- **Agent/orchestration framework (LangChain, LlamaIndex)** — faster to a demo, but abstracts
  away exactly the prompt-assembly and retrieval logic the project exists to practice.
- **Multi-provider abstraction with adapters for several providers now** — rejected as
  premature: no second provider exists to validate the abstraction against, so it would
  likely be designed wrong and reworked later. See the deferred board item above.

## Decision outcome

Chosen option: **direct Anthropic SDK behind a thin internal `LLMClient` interface**, single
implementation. It keeps prompt/context logic fully hand-written (serving the learning goal)
while keeping the door open — not designed — for a second implementation later without a
rewrite of call sites.

### Consequences

- Good: prompt construction, context assembly, and retrieval stay fully visible and owned by
  the app, not hidden behind a framework.
- Good: provider-specific code (auth, request shape, streaming parsing) lives in one place,
  so adding a second implementation later touches one file, not every call site.
- Bad: the interface is unvalidated against a second real provider — it may need to change
  shape when one is actually added (e.g. per-campaign player-supplied keys, see the deferred
  board item).
