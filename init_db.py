import sqlite3
from app.utils import hash_password  # Make sure this import works

conn = sqlite3.connect('users.db')
cursor = conn.cursor()

# Create table if it doesn't exist
cursor.execute('''
CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    email TEXT NOT NULL,
    password TEXT NOT NULL
)
''')

# Check if any users already exist
cursor.execute("SELECT COUNT(*) FROM users")
user_count = cursor.fetchone()[0]

if user_count == 0:
    # Insert only if empty
    cursor.execute("INSERT INTO users (name, email, password) VALUES (?, ?, ?)", 
                   ('John Doe', 'john@example.com', hash_password('password123')))
    cursor.execute("INSERT INTO users (name, email, password) VALUES (?, ?, ?)", 
                   ('Jane Smith', 'jane@example.com', hash_password('secret456')))
    cursor.execute("INSERT INTO users (name, email, password) VALUES (?, ?, ?)", 
                   ('Bob Johnson', 'bob@example.com', hash_password('qwerty789')))
    print("Inserted sample users.")
else:
    print("Users already exist. Skipping insertion.")

conn.commit()
conn.close()
