import sqlite3

def get_db():
    conn = sqlite3.connect('ednars.db')
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    conn = get_db()
    conn.execute('''CREATE TABLE IF NOT EXISTS users (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT, email TEXT UNIQUE, password TEXT,
        q1 TEXT, a1 TEXT, q2 TEXT, a2 TEXT, q3 TEXT, a3 TEXT
    )''')
    conn.commit()
    conn.close()