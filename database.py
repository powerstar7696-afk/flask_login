
import sqlite3

connection = sqlite3.connect("login.db")

cursor = connection.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT NOT NULL,
    password TEXT NOT NULL,
    email TEXT
)
""")

cursor.execute("""
INSERT INTO users (username, password, email)
VALUES (?, ?, ?)
""", ("uday", "python123", "uday@gmail.com"))

connection.commit()

connection.close()

print("Database created successfully!")