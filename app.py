from flask import Flask, jsonify, request, render_template
import crud

app = Flask(__name__)

# ====================== BACKEND API ROUTES ======================

@app.route('/add_user', methods=['POST'])
def add_user():
    data = request.get_json()
    crud.add_user(data['name'], data['email'], data['password'])
    return jsonify({'message': 'User added successfully'})


@app.route('/add_task', methods=['POST'])
def add_task():
    data = request.get_json()
    crud.add_task(
        data['user_id'],
        data['title'],
        data['description'],
        data['due_date'],
        data['priority'],
        data['status']
    )
    return jsonify({'message': 'Task added successfully'})


@app.route('/update_task/<int:id>', methods=['PUT'])
def update_task(id):
    data = request.get_json()
    crud.update_task_status(id, data['status'])
    return jsonify({'message': 'Task updated successfully'})


@app.route('/log_mood', methods=['POST'])
def log_mood():
    data = request.get_json()
    crud.log_mood(data['user_id'], data['date'], data['mood_level'], data['notes'])
    return jsonify({'message': 'Mood logged'})


@app.route('/log_learning', methods=['POST'])
def log_learning():
    data = request.get_json()
    crud.log_learning(data['user_id'], data['topic'], data['progress'], data['date'])
    return jsonify({'message': 'Learning progress added'})


@app.route('/report/<int:user_id>')
def report(user_id):
    data = crud.get_weekly_report(user_id)
    return jsonify(data)


# ============================ GET TASKS ============================

@app.route('/users/<int:user_id>/tasks')
def get_tasks(user_id):
    conn = crud.connect()
    cur = conn.cursor()
    cur.execute("SELECT * FROM Tasks WHERE user_id=?", (user_id,))
    rows = cur.fetchall()

    tasks = []
    for r in rows:
        tasks.append({
            "task_id": r[0],
            "user_id": r[1],
            "title": r[2],
            "description": r[3],
            "due_date": r[4],
            "priority": r[5],
            "status": r[6]
        })

    conn.close()
    return jsonify(tasks)


# ============================ DELETE & GET SINGLE TASK ============================

@app.route('/tasks/<int:task_id>', methods=['DELETE'])
def delete_task(task_id):
    conn = crud.connect()
    cur = conn.cursor()
    cur.execute("DELETE FROM Tasks WHERE task_id=?", (task_id,))
    conn.commit()
    conn.close()
    return jsonify({"message": "Task deleted"})


@app.route('/tasks/<int:task_id>')
def get_task(task_id):
    conn = crud.connect()
    cur = conn.cursor()
    cur.execute("SELECT * FROM Tasks WHERE task_id=?", (task_id,))
    r = cur.fetchone()
    conn.close()

    if not r:
        return jsonify({"error": "Task not found"}), 404

    return jsonify({
        "task_id": r[0],
        "user_id": r[1],
        "title": r[2],
        "description": r[3],
        "due_date": r[4],
        "priority": r[5],
        "status": r[6]
    })


# ============================ MOOD API GET ============================

@app.route('/users/<int:user_id>/mood')
def get_mood(user_id):
    moods = crud.get_moods(user_id)
    out = []
    for m in moods:
        out.append({
            "mood_id": m[0],
            "user_id": m[1],
            "mood_level": m[2],
            "notes": m[3],
            "date": m[4]
        })
    return jsonify(out)


# ============================ LEARNING API GET ============================

@app.route('/users/<int:user_id>/learning')
def get_learning(user_id):
    items = crud.get_learning(user_id)
    out = []
    for l in items:
        out.append({
            "learning_id": l[0],
            "user_id": l[1],
            "topic": l[2],
            "progress": l[3],
            "date": l[4]
        })
    return jsonify(out)


# ====================== FRONTEND ROUTES ======================

@app.route('/')
def index():
    return render_template('index.html')


@app.route('/tasks')
def tasks_page():
    return render_template('tasks.html')


@app.route('/mood')
def mood_page():
    return render_template('mood.html')


@app.route('/learning')
def learning_page():
    return render_template('learning.html')


# ====================== DASHBOARD STATS ======================

@app.route('/stats/total_tasks/<int:user_id>')
def total_tasks(user_id):
    data = crud.get_tasks(user_id)
    return jsonify({"total": len(data)})


@app.route('/stats/avg_mood/<int:user_id>')
def avg_mood(user_id):
    moods = crud.get_moods(user_id)
    if not moods:
        return jsonify({"avg": 0})
    avg = sum([m[2] for m in moods]) / len(moods)
    return jsonify({"avg": round(avg, 2)})


@app.route('/stats/avg_learning/<int:user_id>')
def avg_learning(user_id):
    items = crud.get_learning(user_id)
    if not items:
        return jsonify({"avg": 0})
    avg = sum([l[3] for l in items]) / len(items)
    return jsonify({"avg": round(avg, 2)})


# ====================== MAIN ======================

if __name__ == '__main__':
    app.run(debug=True)
