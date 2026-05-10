import sqlite3

DB_NAME = "healthcare.db"


def get_db():
    conn = sqlite3.connect(DB_NAME)
    conn.row_factory = sqlite3.Row
    return conn


def create_tables():
    conn = get_db()
    cur = conn.cursor()

    cur.execute("""
    CREATE TABLE IF NOT EXISTS health (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT,
        age INTEGER,
        weight REAL,
        height REAL,
        bmi REAL,
        bp TEXT,
        sugar REAL,
        heart_rate INTEGER,
        sleep REAL,
        steps INTEGER
    )
    """)

    cur.execute("""
    CREATE TABLE IF NOT EXISTS medications (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        medicine TEXT,
        dosage TEXT,
        time TEXT,
        status TEXT
    )
    """)

    cur.execute("""
    CREATE TABLE IF NOT EXISTS goals (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        goal TEXT,
        target INTEGER,
        progress INTEGER
    )
    """)

    conn.commit()
    conn.close()