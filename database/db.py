import sqlite3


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
            password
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
        AND password=?
        """,
        (
            email,
            password
        )
    )

    user = cursor.fetchone()

    conn.close()

    return user