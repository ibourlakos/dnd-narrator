# DnD Narrator

An AI Dungeon Master for Dungeons & Dragons 5e campaigns — solo or multiplayer — delivered
as a single-page web application with a chat experience similar to Claude, Gemini, or
DeepSeek, but purpose-built for running a tabletop session.

## Purpose

This project serves four goals at once:

1. **Web developer / player** — build a web app that assists with running single- or
   multi-player D&D 5e campaigns.
2. **Software developer** — a hands-on vehicle for sharpening AI-assisted coding skills
   (MCP, agentic workflows, and related tooling).
3. **AI developer** — a place to practice backend AI engineering: multi-layer context
   storage, prompt engineering, LLM API integration, RAG, and related techniques.
4. **Python developer** — an opportunity to deepen Python skills.

## What it does

The core experience is a single-page chat application, styled like a casual AI chat
interface, but adapted to a D&D session:

- Accepts introductory notes for world building (setting, NPCs, plot hooks, house rules).
- Acts as the Dungeon Master, narrating and adjudicating the session.
- Adapts and evolves the world and story as the session progresses, based on player input.

## Project management

Project work follows the process in [docs/workflow.md](docs/workflow.md): GitHub Issues and
Projects for tracking, decision gates (legal, architecture, context/prompt schema, discovery)
for anything non-trivial, and AI-assisted tooling (MCP, Claude Code skills/subagents) woven
into the day-to-day loop rather than bolted on. See [CLAUDE.md](CLAUDE.md) for AI assistant
guidance.

## Status

v1 stack decided (see [docs/architecture.md](docs/architecture.md) and its ADRs). Implemented
so far: the `api` skeleton (FastAPI + docker-compose runtime) and the initial DB schema
(`users`, `campaigns`, `sessions`, `chat_messages`). No chat UI, DM/session logic, or RAG
pipeline yet. See [CLAUDE.md](CLAUDE.md#status) for build/run/test commands.
