import sqlite3

# Connect to database (it will be created if not exists)
conn = sqlite3.connect('wellness.db')
cursor = conn.cursor()

# Execute SQL commands from models.sql
with open('models.sql', 'r') as f:
    cursor.executescript(f.read())  # <- This line must be indented

print('Database and tables created successfully!')

conn.commit()
conn.close()
