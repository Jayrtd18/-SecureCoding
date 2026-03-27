import sqlite3
import hashlib

conn = sqlite3.connect("users.db")
cursor = conn.cursor()

# Create table
cursor.execute("""
CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT,
    password TEXT
)
""")

# Insert sample user (secure hashed password)
def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()

username = "jayrtd18"
password = hash_password("1234567890")

cursor.execute("INSERT INTO users (username, password) VALUES (?, ?)", (username, password))

conn.commit()
conn.close()

print(" Database setup complete with sample user!")