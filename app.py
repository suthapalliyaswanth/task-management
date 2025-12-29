from flask import Flask, render_template, request, redirect, url_for
import sqlite3

app = Flask(__name__)

def get_db():
    return sqlite3.connect("tasks.db")

@app.route("/")
def index():
    con = get_db()
    cur = con.cursor()
    cur.execute("SELECT * FROM tasks")
    tasks = cur.fetchall()
    con.close()
    return render_template("index.html", tasks=tasks)

@app.route("/add", methods=["GET", "POST"])
def add_task():
    if request.method == "POST":
        title = request.form["title"]
        desc = request.form["description"]
        priority = request.form["priority"]

        con = get_db()
        cur = con.cursor()
        cur.execute(
            "INSERT INTO tasks (title, description, priority) VALUES (?,?,?)",
            (title, desc, priority)
        )
        con.commit()
        con.close()
        return redirect(url_for("index"))
    return render_template("add_task.html")

@app.route("/edit/<int:id>", methods=["GET", "POST"])
def edit_task(id):
    con = get_db()
    cur = con.cursor()

    if request.method == "POST":
        title = request.form["title"]
        desc = request.form["description"]
        priority = request.form["priority"]

        cur.execute(
            "UPDATE tasks SET title=?, description=?, priority=? WHERE id=?",
            (title, desc, priority, id)
        )
        con.commit()
        con.close()
        return redirect(url_for("index"))

    cur.execute("SELECT * FROM tasks WHERE id=?", (id,))
    task = cur.fetchone()
    con.close()
    return render_template("edit_task.html", task=task)

@app.route("/delete/<int:id>", methods=["GET", "POST"])
def delete_task(id):
    con = get_db()
    cur = con.cursor()

    if request.method == "POST":
        cur.execute("DELETE FROM tasks WHERE id=?", (id,))
        con.commit()
        con.close()
        return redirect(url_for("index"))

    cur.execute("SELECT * FROM tasks WHERE id=?", (id,))
    task = cur.fetchone()
    con.close()
    return render_template("delete_task.html", task=task)

if __name__ == "__main__":
    con = get_db()
    con.execute("""
        CREATE TABLE IF NOT EXISTS tasks (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT,
            description TEXT,
            priority TEXT
        )
    """)
    con.close()
    app.run(debug=True)
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080)
