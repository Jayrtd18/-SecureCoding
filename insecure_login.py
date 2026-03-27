import sqlite3

conn = sqlite3.connect("users.db")
cursor = conn.cursor()

def login(username, password):
    query = f"SELECT * FROM users WHERE username='{username}' AND password='{password}'"
    cursor.execute(query)

    result = cursor.fetchone()

    if result:
        print(" Login Success")
    else:
        print(" Login Failed")

# Input
user = input("Enter username: ")
pwd = input("Enter password: ")

login(user, pwd)