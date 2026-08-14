from database.db import get_connection


def register_user(username, password):
    conn = get_connection()

    if conn is None:
        return False

    cursor = conn.cursor()

    try:
        cursor.execute(
            "INSERT INTO users (username, password) VALUES (?, ?)",
            (username, password)
        )
        conn.commit()
        return True
    except Exception:
        return False
    finally:
        conn.close()


def login_user(username, password):
    conn = get_connection()

    if conn is None:
        return None

    cursor = conn.cursor()

    cursor.execute(
        "SELECT * FROM users WHERE username=? AND password=?",
        (username, password)
    )

    user = cursor.fetchone()
    conn.close()

    return user