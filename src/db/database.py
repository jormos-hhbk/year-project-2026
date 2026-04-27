import sqlite3
import hashlib

def init_db():
    conn = sqlite3.connect('game_database.db')
    cursor = conn.cursor()

# user table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE NOT NULL,
            password_hash TEXT NOT NULL,
            language TEXT DEFAULT 'German'
        )
    ''')
#scores table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS GameStats (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER,
            game_type TEXT,
            difficulty INTEGER,
            wins INTEGER DEFAULT 0,
            losses INTEGER DEFAULT 0,
            FOREIGN KEY (user_id) REFERENCES users (id)
        )
    ''')

    conn.commit()
    conn.close()
    print("Data Base initiated")

# Запуск при создании
if __name__ == "__main__":
    init_db()
