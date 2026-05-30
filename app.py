import os

from cs50 import SQL
from flask import Flask, flash, jsonify, redirect, render_template, request, session

# Configure application
app = Flask(__name__)

# Ensure templates are auto-reloaded
app.config["TEMPLATES_AUTO_RELOAD"] = True

# Configure CS50 Library to use SQLite database
db = SQL("sqlite:///todo.db")

@app.after_request
def after_request(response):
    """Ensure responses aren't cached"""
    response.headers["Cache-Control"] = "no-cache, no-store, must-revalidate"
    response.headers["Expires"] = 0
    response.headers["Pragma"] = "no-cache"
    return response

@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":

        # get form data
       task = request.form.get("task")
       due_date = request.form.get("due_date") or None

       if not task:
           return redirect("/")

       db.execute("INSERT INTO tasks (task, due_date) VALUES(?, ?)", task, due_date)
       return redirect("/")

    else:
        # Get all tasks
        rows = db.execute("SELECT * FROM tasks ORDER BY completed ASC, due_date ASC")
        return render_template("index.html", rows=rows)

@app.route("/complete/<int:id>")
def complete(id):
    db.execute("UPDATE tasks SET completed = 1 WHERE id = ?", id)
    return redirect("/")

@app.route("/delete/<int:id>")
def delete(id):
    db.execute("DELETE FROM tasks WHERE id = ?", id)
    return redirect("/")
