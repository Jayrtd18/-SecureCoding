import sqlite3
import hashlib

conn = sqlite3.connect("users.db")
cursor = conn.cursor()

def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()

def login(username, password):
    hashed = hash_password(password)

    query = "SELECT * FROM users WHERE username=? AND password=?"
    cursor.execute(query, (username, hashed))

    result = cursor.fetchone()

    if result:
        print(" Secure Login Success")
    else:
        print(" Login Failed")

# Input
user = input("Enter username: ")
pwd = input("Enter password: ")

login(user, pwd)