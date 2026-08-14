import sqlite3
from config.settings import DATABASE_PATH
import os

# Ensure parent directory exists
os.makedirs(os.path.dirname(str(DATABASE_PATH)), exist_ok=True)

conn = sqlite3.connect(DATABASE_PATH)
cursor = conn.cursor()

# USERS TABLE
cursor.execute("""
CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT UNIQUE,
    password TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
)
""")

# BMI TABLE
cursor.execute("""
CREATE TABLE IF NOT EXISTS bmi_records (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    category TEXT,
    value REAL
)
""")

# CHAT TABLE
cursor.execute("""
CREATE TABLE IF NOT EXISTS chat_history (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_message TEXT,
    bot_response TEXT
)
""")

conn.commit()
conn.close()

print(f"Database initialized successfully: {DATABASE_PATH}")