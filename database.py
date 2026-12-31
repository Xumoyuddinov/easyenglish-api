import sqlite3
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
DATABASE_PATH = BASE_DIR / "vocabulary.db"

# Connect to our database.
# If it doesn't exist, Python creates it.
def connect_db():
    return sqlite3.connect(DATABASE_PATH)


# Create the vocabulary table
def create_database():
    connection = connect_db()
    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS vocabulary (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            word TEXT NOT NULL,
            translation TEXT NOT NULL,
            example TEXT NOT NULL,
            level TEXT NOT NULL
        )
    """)

    connection.commit()
    connection.close()


# Add our first 10 English words
def add_words():
    words = [
        ("Apple", "Olma", "I eat an apple.", "A1"),
        ("Book", "Kitob", "I read a book.", "A1"),
        ("Beautiful", "Chiroyli", "This is a beautiful place.", "A1"),
        ("Friend", "Do'st", "He is my friend.", "A1"),
        ("House", "Uy", "My house is big.", "A1"),
        ("Learn", "O'rganmoq", "I learn English every day.", "A1"),
        ("Happy", "Xursand", "She is very happy.", "A1"),
        ("Water", "Suv", "I drink water.", "A1"),
        ("Work", "Ishlamoq", "I work every day.", "A1"),
        ("Travel", "Sayohat qilmoq", "I like to travel.", "A1"),
        ("Change" , "O'zgartirmoq" , "I change my password every day","A2"),
        ("Morning", "Ertalab", "I wake up in the morning.", "A1"),
    ]

    connection = connect_db()
    cursor = connection.cursor()

    cursor.executemany("""
        INSERT INTO vocabulary (word, translation, example, level)
        SELECT ?, ?, ?, ?
        WHERE NOT EXISTS (
            SELECT 1 FROM vocabulary WHERE word = ?
        )
    """, [(*word, word[0]) for word in words])

    connection.commit()
    connection.close()

def get_words():
    connection = connect_db()
    cursor = connection.cursor()

    cursor.execute("""
        SELECT word, translation, example, level
        FROM vocabulary
    """)

    words = cursor.fetchall()
    connection.close()

    return words

if __name__ == "__main__":
    create_database()
    add_words()
    print("Vocabulary database created successfully!")
