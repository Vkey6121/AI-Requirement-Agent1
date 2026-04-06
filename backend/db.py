import sqlite3

conn = sqlite3.connect("stories.db", check_same_thread=False)
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS stories(
id INTEGER PRIMARY KEY AUTOINCREMENT,
story TEXT,
status TEXT
)
""")

conn.commit()

def save_story(story):
    cursor.execute(
        "INSERT INTO stories(story,status) VALUES (?,?)",
        (story,"Pending")
    )
    conn.commit()

def get_stories():
    cursor.execute("SELECT * FROM stories")
    return cursor.fetchall()

def approve_story(id):
    cursor.execute(
        "UPDATE stories SET status='Approved' WHERE id=?",
        (id,)
    )
    conn.commit()