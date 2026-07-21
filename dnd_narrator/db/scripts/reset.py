"""Drop the schema, re-run migrations, re-seed. Exits 1 on any failure so the
reset-and-reseed cycle is a real, checkable contract (usable as a CI step later)."""

import sys

from alembic import command
from alembic.config import Config
from sqlalchemy import text

from dnd_narrator.db.engine import engine
from dnd_narrator.db.scripts import seed


def main() -> None:
    with engine.connect() as conn:
        conn.execution_options(isolation_level="AUTOCOMMIT")
        conn.execute(text("DROP SCHEMA public CASCADE"))
        conn.execute(text("CREATE SCHEMA public"))

    command.upgrade(Config("alembic.ini"), "head")
    seed.main()


if __name__ == "__main__":
    try:
        main()
    except Exception as exc:  # noqa: BLE001 — top-level script boundary
        print(f"reset failed: {exc}", file=sys.stderr)
        sys.exit(1)
