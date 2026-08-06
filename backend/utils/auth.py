"""Small SQLite-backed authentication service for HireFlow."""

from __future__ import annotations

import hashlib
import hmac
import os
import secrets
import sqlite3
from dataclasses import dataclass

from .constants import SQLITE_DB_PATH


@dataclass(frozen=True)
class AuthenticatedUser:
    """The non-sensitive account fields used by the Streamlit session."""

    user_id: int
    name: str
    email: str


def _connection() -> sqlite3.Connection:
    SQLITE_DB_PATH.parent.mkdir(parents=True, exist_ok=True)
    return sqlite3.connect(SQLITE_DB_PATH)


def _hash_password(password: str, salt: bytes | None = None) -> str:
    salt = salt or secrets.token_bytes(16)
    digest = hashlib.pbkdf2_hmac("sha256", password.encode("utf-8"), salt, 210_000)
    return f"{salt.hex()}${digest.hex()}"


def _verify_password(password: str, stored_hash: str) -> bool:
    try:
        salt_hex, digest_hex = stored_hash.split("$", maxsplit=1)
        expected = _hash_password(password, bytes.fromhex(salt_hex)).split("$", maxsplit=1)[1]
    except (TypeError, ValueError):
        return False
    return hmac.compare_digest(expected, digest_hex)


def initialize_auth() -> None:
    """Create the accounts table and optionally provision an environment user."""
    with _connection() as connection:
        connection.execute(
            """
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                email TEXT NOT NULL UNIQUE COLLATE NOCASE,
                password_hash TEXT NOT NULL,
                created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
            )
            """
        )

    bootstrap_email = os.getenv("HIREFLOW_ADMIN_EMAIL", "").strip().lower()
    bootstrap_password = os.getenv("HIREFLOW_ADMIN_PASSWORD", "")
    if bootstrap_email and bootstrap_password and not account_exists(bootstrap_email):
        register_user(os.getenv("HIREFLOW_ADMIN_NAME", "HireFlow Admin"), bootstrap_email, bootstrap_password)


def account_exists(email: str) -> bool:
    """Return whether an email is already registered."""
    with _connection() as connection:
        return connection.execute("SELECT 1 FROM users WHERE email = ?", (email.strip().lower(),)).fetchone() is not None


def register_user(name: str, email: str, password: str) -> AuthenticatedUser:
    """Validate and create an account without storing plaintext passwords."""
    clean_name = name.strip()
    clean_email = email.strip().lower()
    if len(clean_name) < 2:
        raise ValueError("Enter your full name.")
    if "@" not in clean_email or clean_email.startswith("@"):
        raise ValueError("Enter a valid work email address.")
    if len(password) < 8:
        raise ValueError("Password must contain at least 8 characters.")
    try:
        with _connection() as connection:
            cursor = connection.execute(
                "INSERT INTO users (name, email, password_hash) VALUES (?, ?, ?)",
                (clean_name, clean_email, _hash_password(password)),
            )
    except sqlite3.IntegrityError as exc:
        raise ValueError("An account with that email already exists.") from exc
    return AuthenticatedUser(cursor.lastrowid, clean_name, clean_email)


def authenticate_user(email: str, password: str) -> AuthenticatedUser | None:
    """Return the matching account when its password is valid."""
    clean_email = email.strip().lower()
    with _connection() as connection:
        row = connection.execute(
            "SELECT id, name, email, password_hash FROM users WHERE email = ?", (clean_email,)
        ).fetchone()
    if row is None or not _verify_password(password, row[3]):
        return None
    return AuthenticatedUser(user_id=row[0], name=row[1], email=row[2])
