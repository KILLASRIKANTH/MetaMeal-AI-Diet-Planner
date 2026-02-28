import sqlite3


# =====================================
# DATABASE CONNECTION
# =====================================
def get_connection():
    conn = sqlite3.connect("health_ai.db")
    conn.row_factory = sqlite3.Row   # Enables dictionary-style access
    return conn


# =====================================
# USER TABLE
# =====================================
def create_table():
    with get_connection() as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                age INTEGER,
                gender TEXT,
                height REAL,
                weight REAL,
                activity_level TEXT,
                goal TEXT
            )
        """)
        conn.commit()


def add_user(name, age, gender, height, weight, activity_level, goal):
    with get_connection() as conn:
        conn.execute("""
            INSERT INTO users
            (name, age, gender, height, weight, activity_level, goal)
            VALUES (?, ?, ?, ?, ?, ?, ?)
        """, (name, age, gender, height, weight, activity_level, goal))
        conn.commit()


def get_user(name):
    with get_connection() as conn:
        cursor = conn.execute("""
            SELECT age, gender, height, weight, activity_level, goal
            FROM users
            WHERE name = ?
            ORDER BY id DESC
            LIMIT 1
        """, (name,))
        return cursor.fetchone()


# =====================================
# CALORIE LOG TABLE
# =====================================
def create_log_table():
    with get_connection() as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS calorie_logs (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                date TEXT NOT NULL,
                required_calories REAL,
                consumed_calories REAL
            )
        """)
        conn.commit()


def add_log(name, date, required, consumed):
    with get_connection() as conn:
        conn.execute("""
            INSERT INTO calorie_logs
            (name, date, required_calories, consumed_calories)
            VALUES (?, ?, ?, ?)
        """, (name, date, required, consumed))
        conn.commit()


def get_logs(name):
    with get_connection() as conn:
        cursor = conn.execute("""
            SELECT date, required_calories, consumed_calories
            FROM calorie_logs
            WHERE name = ?
            ORDER BY date ASC
        """, (name,))
        return cursor.fetchall()


# =====================================
# AUTH TABLE (LOGIN SYSTEM)
# =====================================
def create_auth_table():
    with get_connection() as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS auth_users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                username TEXT UNIQUE NOT NULL,
                password TEXT NOT NULL
            )
        """)
        conn.commit()


def register_user(username, password):
    try:
        with get_connection() as conn:
            conn.execute("""
                INSERT INTO auth_users (username, password)
                VALUES (?, ?)
            """, (username, password))
            conn.commit()
        return True
    except sqlite3.IntegrityError:
        return False


def login_user(username, password):
    with get_connection() as conn:
        cursor = conn.execute("""
            SELECT * FROM auth_users
            WHERE username = ? AND password = ?
        """, (username, password))
        return cursor.fetchone()