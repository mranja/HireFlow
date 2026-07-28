"""One-time migration: add performance indexes to HireFlow SQLite databases.

Run from the project root:
    python -m backend.database.add_indexes

The script is idempotent — every statement uses CREATE INDEX IF NOT EXISTS,
so it is safe to run more than once.
"""

from __future__ import annotations

import sqlite3
from pathlib import Path

from HireFlow.backend.utils.constants import SQLITE_DB_PATH

# Also apply to the top-level database copy used by the frontend utils.
_FRONTEND_DB_PATH = Path(__file__).resolve().parents[2] / "database" / "hireflow.db"

# ---------------------------------------------------------------------------
# Index definitions
# ---------------------------------------------------------------------------

CANDIDATE_INDEXES_SQL: list[str] = [
    "CREATE INDEX IF NOT EXISTS idx_candidates_department ON candidates (department);",
    "CREATE INDEX IF NOT EXISTS idx_candidates_status ON candidates (status);",
    "CREATE INDEX IF NOT EXISTS idx_candidates_current_stage ON candidates (current_stage);",
    "CREATE INDEX IF NOT EXISTS idx_candidates_applied_date ON candidates (applied_date);",
    "CREATE INDEX IF NOT EXISTS idx_candidates_recruiter ON candidates (recruiter);",
    "CREATE INDEX IF NOT EXISTS idx_candidates_dept_status ON candidates (department, status);",
]

INTERVIEW_INDEXES_SQL: list[str] = [
    "CREATE INDEX IF NOT EXISTS idx_interviews_candidate_id ON interviews (candidate_id);",
    "CREATE INDEX IF NOT EXISTS idx_interviews_interviewer ON interviews (interviewer);",
    "CREATE INDEX IF NOT EXISTS idx_interviews_date ON interviews (date);",
    "CREATE INDEX IF NOT EXISTS idx_interviews_result ON interviews (result);",
    "CREATE INDEX IF NOT EXISTS idx_interviews_round ON interviews (round);",
]

ALL_INDEXES_SQL: list[str] = CANDIDATE_INDEXES_SQL + INTERVIEW_INDEXES_SQL


def apply_indexes(db_path: Path) -> None:
    """Apply all performance indexes to the given SQLite database."""
    if not db_path.exists():
        print(f"  ⏭  Skipped (file not found): {db_path}")
        return

    conn = sqlite3.connect(db_path)
    try:
        for statement in ALL_INDEXES_SQL:
            conn.execute(statement)
        conn.commit()
        print(f"  ✅ Indexes applied: {db_path}")
    finally:
        conn.close()


def main() -> None:
    """Apply indexes to all known HireFlow database files."""
    print("HireFlow — SQLite Index Migration")
    print("=" * 40)

    for db_path in (SQLITE_DB_PATH, _FRONTEND_DB_PATH):
        apply_indexes(db_path)

    print("\nDone.")


if __name__ == "__main__":
    main()
