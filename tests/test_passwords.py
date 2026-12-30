"""Checks that passwords are stored as hashes and that login still works.

Each test uses its own temporary database. Run: python -m pytest tests/test_passwords.py
"""
import sqlite3

import pytest

from database.db import create_user, create_users_table, login_user


@pytest.fixture(autouse=True)
def temporary_database(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    create_users_table()


def stored_password(email):
    conn = sqlite3.connect("jobboard.db")
    row = conn.execute("SELECT password FROM users WHERE email=?", (email,)).fetchone()
    conn.close()
    return row[0]


def add_old_account(email, password):
    """Add an account the way the app did before passwords were hashed."""
    conn = sqlite3.connect("jobboard.db")
    conn.execute(
        "INSERT INTO users (name,email,password) VALUES(?,?,?)",
        ("Old User", email, password),
    )
    conn.commit()
    conn.close()


def test_password_is_not_stored_as_text():
    create_user("Asha", "asha@example.com", "blue-kettle-42")
    assert "blue-kettle-42" not in stored_password("asha@example.com")


def test_same_password_gives_different_hashes():
    create_user("Asha", "asha@example.com", "blue-kettle-42")
    create_user("Ravi", "ravi@example.com", "blue-kettle-42")
    assert stored_password("asha@example.com") != stored_password("ravi@example.com")


def test_login_with_correct_password():
    create_user("Asha", "asha@example.com", "blue-kettle-42")
    user = login_user("asha@example.com", "blue-kettle-42")
    # The login page reads the name and email from these positions.
    assert user[1] == "Asha"
    assert user[2] == "asha@example.com"


def test_login_is_refused():
    create_user("Asha", "asha@example.com", "blue-kettle-42")
    assert login_user("asha@example.com", "wrong") is None
    assert login_user("nobody@example.com", "blue-kettle-42") is None


def test_stored_hash_cannot_be_used_as_password():
    create_user("Asha", "asha@example.com", "blue-kettle-42")
    assert login_user("asha@example.com", stored_password("asha@example.com")) is None


def test_old_account_is_converted_at_login():
    add_old_account("old@example.com", "green-lamp-7")
    assert login_user("old@example.com", "wrong") is None
    assert stored_password("old@example.com") == "green-lamp-7"
    assert login_user("old@example.com", "green-lamp-7")[1] == "Old User"
    assert "green-lamp-7" not in stored_password("old@example.com")
    assert login_user("old@example.com", "green-lamp-7")[1] == "Old User"


def test_duplicate_email_is_still_refused():
    create_user("Asha", "asha@example.com", "blue-kettle-42")
    with pytest.raises(sqlite3.IntegrityError):
        create_user("Other", "asha@example.com", "another")
