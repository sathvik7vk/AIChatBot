import sqlite3
from pathlib import Path


# Find the project root directory
PROJECT_ROOT = Path(__file__).resolve().parents[2]

# Define database location
DB_PATH = PROJECT_ROOT / "data" / "conversations" / "chatbot.db"

# Create directory if it doesn't exist
DB_PATH.parent.mkdir(parents=True, exist_ok=True)


# Connect to database
connection = sqlite3.connect(DB_PATH)

cursor = connection.cursor()

# Enable foreign key constraints
cursor.execute("PRAGMA foreign_keys = ON")

# Create conversations table
cursor.execute("""
    CREATE TABLE IF NOT EXISTS conversations (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        title TEXT,
        created_at TEXT DEFAULT CURRENT_TIMESTAMP
    )
""")

# Create messages table
cursor.execute("""
    CREATE TABLE IF NOT EXISTS messages (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        conversation_id INTEGER NOT NULL,
        role TEXT NOT NULL,
        content TEXT NOT NULL,
        created_at TEXT DEFAULT CURRENT_TIMESTAMP,

        FOREIGN KEY (conversation_id)
        REFERENCES conversations(id)
        ON DELETE CASCADE
    )
""")

connection.commit()

print("Database and tables created successfully!")

connection.close()


