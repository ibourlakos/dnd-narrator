# Legal Policy

Status: project license itself still TBD. Dependency checks below have started landing as
real packages get added (issues #2, #3).

## Dependencies

Before adding any Python package: check its license is compatible with this project's chosen
license (TBD) — permissive licenses (MIT, BSD, Apache-2.0) are safe by default; anything
copyleft (GPL family) needs a deliberate decision, not a default `pip install`.

### Checked so far

| Package | License | Note |
|---|---|---|
| `fastapi` | MIT | permissive |
| `uvicorn[standard]` | BSD-3-Clause | permissive |
| `sqlalchemy` | MIT | permissive |
| `alembic` | MIT | permissive |
| `psycopg[binary]` | LGPL-3.0, with linking exception | copyleft — deliberate decision, not a default. Used as an unmodified runtime dependency (not statically linked/redistributed as modified source), so practical obligations are minimal. Chosen over the fully-permissive but smaller/less-proven `pg8000` (BSD-3-Clause) because psycopg is the de facto SQLAlchemy/Postgres driver. Revisit if this project's own license (still TBD) makes LGPL a hard blocker. |
| `pytest` (dev only) | MIT | permissive |

## D&D 5e content

Wizards of the Coast releases 5e rules content under the System Reference Document (SRD),
available under the Creative Commons license (as of the 5.1 SRD) or the older Open Gaming
License (OGL) for earlier material. Any rules text, stat blocks, or reference tables baked
into this project (seed data, prompt context, RAG corpus) must be sourced from SRD content
under its current license — not copied from the Player's Handbook or other non-SRD
sourcebooks.

Referenced by the Legal gate in [docs/workflow.md](workflow.md#legal-gate).
