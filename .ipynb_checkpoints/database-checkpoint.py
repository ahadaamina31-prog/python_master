import sqlite3

conn = sqlite3.connect("python_learning.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS progress (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    lesson_name TEXT,
    completed INTEGER
)
""")

conn.commit()
conn.close()

