# 0002: Frontend — server-rendered Jinja2 + HTMX

## Status

Accepted

## Context and problem statement

The chat UI needs to render conversation state, submit player input, and stream DM responses
token-by-token. Effort priority for v1 was set explicitly to "working app first," not
frontend-as-a-learning-target ([README.md](../../../README.md) goals 2–4 are backend/AI/Python
focused). What should render the chat interface?

## Decision drivers

- Priority is fastest path to a working end-to-end app, not frontend framework depth.
- Everything should package into Docker with minimal moving parts (no separate frontend
  build/serve pipeline if avoidable).
- Streaming DM responses into the chat view is required.

## Considered options

- **Server-rendered Jinja2 (FastAPI) + HTMX** — interactivity (including SSE streaming) via
  HTML-over-the-wire, no separate JS build toolchain, single Docker image with the API.
- **React (or Vue/Svelte) SPA** — richer client-side state management, better fit for a
  genuinely complex multiplayer chat UI, but requires a second toolchain (npm/vite), a second
  language surface, and duplicates state between client and server.

## Decision outcome

Chosen option: **Jinja2 + HTMX**, because it satisfies the streaming requirement via SSE
without adding a build pipeline, and collapses frontend + backend into one Docker service —
directly serving the "working app first, Docker-everything" constraints. A SPA is not ruled
out permanently — see Consequences.

### Consequences

- Good: one language (Python) end-to-end, one container, no separate frontend deploy story.
- Good: HTMX's SSE extension covers the immediate streaming-chat requirement.
- Bad: HTMX is a weaker fit for rich, stateful multiplayer session views (e.g. multiple
  players' turn state, live presence) if that complexity grows — revisit with a SPA if HTMX
  starts fighting the UI rather than enabling it.
