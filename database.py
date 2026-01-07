import sqlite3

# Connect to SQLite database (or create if not exist)
conn = sqlite3.connect("mood.db", check_same_thread=False)
cursor = conn.cursor()

# Create table to store mood history
cursor.execute("""
CREATE TABLE IF NOT EXISTS mood (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    emotion TEXT,
    task TEXT
)
""")
conn.commit()

def save_emotion(emotion, task):
    """
    Save detected emotion and recommended task to DB
    """
    cursor.execute("INSERT INTO mood (emotion, task) VALUES (?, ?)", (emotion, task))
    conn.commit()
