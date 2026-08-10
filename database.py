import sqlite3
import os
from config import DATABASE_PATH

def get_connection():
    return sqlite3.connect(DATABASE_PATH, check_same_thread=False)

def init_db():
    conn = get_connection()
    c = conn.cursor()
    
    # Users table
    c.execute('''
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE NOT NULL,
            password_hash TEXT NOT NULL,
            target_role TEXT,
            preferred_companies TEXT
        )
    ''')
    
    # Tests history table
    c.execute('''
        CREATE TABLE IF NOT EXISTS tests_history (
            test_id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER,
            filters TEXT,
            score REAL,
            total_marks REAL,
            timestamp DATETIME DEFAULT CURRENT_TIMESTAMP,
            duration TEXT,
            FOREIGN KEY(user_id) REFERENCES users(id)
        )
    ''')
    
    # Test details table
    c.execute('''
        CREATE TABLE IF NOT EXISTS test_details (
            detail_id INTEGER PRIMARY KEY AUTOINCREMENT,
            test_id INTEGER,
            question TEXT,
            user_answer TEXT,
            correct_answer TEXT,
            feedback TEXT,
            score_breakdown REAL,
            time_spent TEXT,
            FOREIGN KEY(test_id) REFERENCES tests_history(test_id)
        )
    ''')
    
    conn.commit()
    conn.close()

# Initialize DB on load if needed
init_db()
