import hashlib
import hmac
import os
import sqlite3


HASH_PREFIX = "scrypt$"


def hash_password(password, salt=None):
    """Return the password as a salted scrypt hash, which cannot be read back."""

    salt = salt or os.urandom(16)

    digest = hashlib.scrypt(
        password.encode("utf-8"),
        salt=salt,
        n=2**14,
        r=8,
        p=5
    )

    return f"{HASH_PREFIX}{salt.hex()}${digest.hex()}"


def check_password(password, stored):
    """Compare a typed password with the stored value."""

    if stored.startswith(HASH_PREFIX):
        salt = bytes.fromhex(stored.split("$")[1])
        password = hash_password(password, salt)

    # Accounts created before hashing still hold plain text here.
    return hmac.compare_digest(
        password.encode("utf-8"),
        stored.encode("utf-8")
    )


def create_users_table():

    conn = sqlite3.connect("jobboard.db")

    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS users(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT,
            email TEXT UNIQUE,
            password TEXT
        )
    """)

    conn.commit()
    conn.close()


def create_user(
    name,
    email,
    password
):

    conn = sqlite3.connect("jobboard.db")

    cursor = conn.cursor()

    cursor.execute(
        """
        INSERT INTO users
        (name,email,password)
        VALUES(?,?,?)
        """,
        (
            name,
            email,
            hash_password(password)
        )
    )

    conn.commit()
    conn.close()


def login_user(
    email,
    password
):

    conn = sqlite3.connect("jobboard.db")

    cursor = conn.cursor()

    cursor.execute(
        """
        SELECT *
        FROM users
        WHERE email=?
        """,
        (email,)
    )

    user = cursor.fetchone()

    if user and not check_password(password, user[3]):
        user = None

    # Replace an old plain text password with a hash.
    if user and not user[3].startswith(HASH_PREFIX):

        cursor.execute(
            "UPDATE users SET password=? WHERE id=?",
            (hash_password(password), user[0])
        )

        conn.commit()

    conn.close()

    return user