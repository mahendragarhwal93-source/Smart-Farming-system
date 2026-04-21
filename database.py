import sqlite3

def init_db():
    conn = sqlite3.connect("farm.db")
    cur = conn.cursor()

    cur.execute("""
    CREATE TABLE IF NOT EXISTS records(
        state TEXT,
        crop TEXT,
        profit INTEGER
    )
    """)

    conn.commit()
    conn.close()

def save_record(state, crop, profit):
    conn = sqlite3.connect("farm.db")
    cur = conn.cursor()

    cur.execute("INSERT INTO records VALUES (?,?,?)",(state,crop,profit))

    conn.commit()
    conn.close()