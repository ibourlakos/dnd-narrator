# Git Policy

## Branch naming

| Prefix | Used for |
|---|---|
| `feat/<short-name>` | Feature path (workflow [B]) |
| `fix/<short-name>` | Bugfix path (workflow [C]) |
| `docs/<short-name>` | Docs refactor (workflow [G]) |

Hotfixes (workflow [D]) may commit directly to `main` when between features, or use a
throwaway branch if `main` is protected.

## Commit / PR title convention

Conventional Commits style: `<type>(<scope>): <description>`.

| Type | Meaning |
|---|---|
| `feat` | New behaviour |
| `fix` | Bug or hotfix |
| `docs` | Documentation only |
| `chore` | Process/bookkeeping (dependency bumps, project-board maintenance) |
| `refactor` | Behaviour-preserving code change outside the Feature/Bugfix cycle |

Include `Closes #N` / `Fixes #N` in the commit or PR body to auto-close the linked GitHub
Issue on merge.

## Merge strategy

Prefer squash merge into `main` — one commit per issue keeps history readable. `main` is
protected: CI must pass before merge.

See [docs/workflow.md](workflow.md) for the full process this policy plugs into.
