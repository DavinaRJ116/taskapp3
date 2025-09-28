from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

# In-memory storage
tasks = [
    {"id": 1, "title": "Buy groceries", "desc": "Milk, Bread, Eggs", "status": "Pending"},
    {"id": 2, "title": "Read Flask docs", "desc": "Focus on routing and templates", "status": "Done"}
]

# Home / Task List
@app.route("/")
def task_list():
    return render_template("tasks.html", tasks=tasks)

# Add Task
@app.route("/add", methods=["GET", "POST"])
def add_task():
    if request.method == "POST":
        new_id = max([t["id"] for t in tasks], default=0) + 1
        title = request.form.get("title")
        desc = request.form.get("desc")
        tasks.append({"id": new_id, "title": title, "desc": desc, "status": "Pending"})
        return redirect(url_for("task_list"))
    return render_template("add_task.html")

# Mark as Done
@app.route("/done/<int:task_id>")
def mark_done(task_id):
    for task in tasks:
        if task["id"] == task_id:
            task["status"] = "Done"
            break
    return redirect(url_for("task_list"))

# Delete Task
@app.route("/delete/<int:task_id>")
def delete_task(task_id):
    global tasks
    tasks = [t for t in tasks if t["id"] != task_id]
    return redirect(url_for("task_list"))

if __name__ == "__main__":
    app.run(debug=True)
