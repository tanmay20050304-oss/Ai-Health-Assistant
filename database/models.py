"""
=========================================
Database Models
=========================================

Author: Tanmay Paul
Project: AI Health Assistant

Creates:
1. users
2. bmi_records
3. chat_history
4. reports
5. medicine_reminders

=========================================
"""

import sys
from pathlib import Path

# =========================================
# PROJECT ROOT
# =========================================

ROOT_DIR = Path(__file__).resolve().parent.parent

if str(ROOT_DIR) not in sys.path:
    sys.path.append(str(ROOT_DIR))

from database.db import get_connection


# =========================================
# USERS TABLE
# =========================================

CREATE_USERS_TABLE = """
CREATE TABLE IF NOT EXISTS users (

    id INTEGER PRIMARY KEY AUTOINCREMENT,

    username TEXT UNIQUE NOT NULL,

    password TEXT NOT NULL,

    name TEXT,

    age INTEGER,

    gender TEXT,

    height REAL,

    weight REAL,

    blood_group TEXT,

    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
"""


# =========================================
# BMI RECORDS TABLE
# =========================================

CREATE_BMI_TABLE = """
CREATE TABLE IF NOT EXISTS bmi_records (

    id INTEGER PRIMARY KEY AUTOINCREMENT,

    user_id INTEGER NOT NULL,

    height REAL NOT NULL,

    weight REAL NOT NULL,

    bmi REAL NOT NULL,

    category TEXT NOT NULL,

    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,

    FOREIGN KEY (user_id)
    REFERENCES users(id)
);
"""


# =========================================
# CHAT HISTORY TABLE
# =========================================

CREATE_CHAT_HISTORY_TABLE = """
CREATE TABLE IF NOT EXISTS chat_history (

    id INTEGER PRIMARY KEY AUTOINCREMENT,

    user_id INTEGER,

    question TEXT NOT NULL,

    answer TEXT NOT NULL,

    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,

    FOREIGN KEY (user_id)
    REFERENCES users(id)
);
"""


# =========================================
# REPORTS TABLE
# =========================================

CREATE_REPORTS_TABLE = """
CREATE TABLE IF NOT EXISTS reports (

    id INTEGER PRIMARY KEY AUTOINCREMENT,

    user_id INTEGER,

    file_name TEXT NOT NULL,

    extracted_text TEXT,

    upload_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,

    FOREIGN KEY (user_id)
    REFERENCES users(id)
);
"""


# =========================================
# MEDICINE REMINDER TABLE
# =========================================

CREATE_MEDICINE_REMINDER_TABLE = """
CREATE TABLE IF NOT EXISTS medicine_reminders (

    id INTEGER PRIMARY KEY AUTOINCREMENT,

    medicine_name TEXT NOT NULL,

    reminder_time TEXT NOT NULL,

    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
"""


# =========================================
# CREATE ALL TABLES
# =========================================

def create_tables():

    connection = None

    try:

        connection = get_connection()

        if connection is None:
            print("❌ Database connection failed.")
            return False

        cursor = connection.cursor()

        # Create users table
        cursor.execute(CREATE_USERS_TABLE)

        # Create BMI table
        cursor.execute(CREATE_BMI_TABLE)

        # Create chat history table
        cursor.execute(CREATE_CHAT_HISTORY_TABLE)

        # Create reports table
        cursor.execute(CREATE_REPORTS_TABLE)

        # Create medicine reminder table
        cursor.execute(CREATE_MEDICINE_REMINDER_TABLE)

        # Save changes
        connection.commit()

        print("✅ Database tables created successfully.")

        return True

    except Exception as error:

        print(f"❌ Error creating tables: {error}")

        return False

    finally:

        if connection:
            connection.close()


# =========================================
# SHOW TABLES
# =========================================

def show_tables():

    connection = None

    try:

        connection = get_connection()

        if connection is None:
            print("❌ Database connection failed.")
            return

        cursor = connection.cursor()

        cursor.execute(
            """
            SELECT name
            FROM sqlite_master
            WHERE type='table'
            ORDER BY name;
            """
        )

        tables = cursor.fetchall()

        print("\n📋 Available Tables:\n")

        if not tables:
            print("No tables found.")
            return

        for table in tables:

            try:
                print(f"✅ {table['name']}")

            except Exception:
                print(f"✅ {table[0]}")

    except Exception as error:

        print(f"❌ Error fetching tables: {error}")

    finally:

        if connection:
            connection.close()


# =========================================
# SHOW USERS COLUMNS
# =========================================

def show_users_columns():

    connection = None

    try:

        connection = get_connection()

        if connection is None:
            print("❌ Database connection failed.")
            return

        cursor = connection.cursor()

        cursor.execute("PRAGMA table_info(users)")

        columns = cursor.fetchall()

        print("\n👤 Users Table Columns:\n")

        for column in columns:

            try:
                print(
                    f"✅ {column['name']} "
                    f"({column['type']})"
                )

            except Exception:
                print(
                    f"✅ {column[1]} "
                    f"({column[2]})"
                )

    except Exception as error:

        print(
            f"❌ Error checking users table: {error}"
        )

    finally:

        if connection:
            connection.close()


# =========================================
# MAIN
# =========================================

if __name__ == "__main__":

    print("\n=========================================")
    print("AI HEALTH ASSISTANT DATABASE")
    print("=========================================\n")

    # Create all tables
    create_tables()

    # Show available tables
    show_tables()

    # Show users table structure
    show_users_columns()

    print("\n=========================================")
    print("Database initialization completed.")
    print("=========================================\n")