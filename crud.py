import sqlite3


DB = 'wellness.db'


def connect():
    return sqlite3.connect(DB)


def add_user(name, email, password):
    conn = connect()
    cur = conn.cursor()
    cur.execute('INSERT INTO Users (name, email, password) VALUES (?, ?, ?)', (name, email, password))
    conn.commit()
    conn.close()


def add_task(user_id, title, description, due_date, status):
    conn = connect()
    cur = conn.cursor()
    cur.execute('INSERT INTO Tasks (user_id, title, description, due_date, status) VALUES (?, ?, ?, ?, ?)', (user_id, title, description, due_date, status))
    conn.commit()
    conn.close()


def update_task_status(task_id, status):
    conn = connect()
    cur = conn.cursor()
    cur.execute('UPDATE Tasks SET status=? WHERE task_id=?', (status, task_id))
    conn.commit()
    conn.close()


def log_mood(user_id, date, mood_level, notes):
    conn = connect()
    cur = conn.cursor()
    cur.execute('INSERT INTO Mood (user_id, date, mood_level, notes) VALUES (?, ?, ?, ?)', (user_id, date, mood_level, notes))
    conn.commit()
    conn.close()


def log_learning(user_id, topic, progress, date):
    conn = connect()
    cur = conn.cursor()
    cur.execute('INSERT INTO Learning (user_id, topic, progress, date) VALUES (?, ?, ?, ?)', (user_id, topic, progress, date))
    conn.commit()
    conn.close()


def get_weekly_report(user_id):
    conn = connect()
    cur = conn.cursor()
    cur.execute('SELECT title, status FROM Tasks WHERE user_id=?', (user_id,))
    tasks = cur.fetchall()
    cur.execute('SELECT date, mood_level FROM Mood WHERE user_id=?', (user_id,))
    moods = cur.fetchall()
    cur.execute('SELECT topic, progress FROM Learning WHERE user_id=?', (user_id,))
    learning = cur.fetchall()
    conn.close()
    return {'tasks': tasks, 'moods': moods, 'learning': learning}