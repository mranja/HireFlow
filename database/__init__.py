"""Database package initialization."""

from database.database import (
    delete_candidate,
    get_all_candidates,
    insert_candidate,
    update_candidate,
)

__all__ = [
    "delete_candidate",
    "get_all_candidates",
    "insert_candidate",
    "update_candidate",
]
