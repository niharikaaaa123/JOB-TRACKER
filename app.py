"""Job Application Tracker: Flask + SQLite."""
import os
import sqlite3
from datetime import date

from flask import Flask, abort, g, redirect, render_template, request, url_for

STATUSES = ["Applied", "Interview", "Offer", "Rejected"]

app = Flask(__name__)
app.config["DATABASE"] = os.path.join(app.root_path, "jobs.db")


def get_db():
    if "db" not in g:
        g.db = sqlite3.connect(app.config["DATABASE"])
        g.db.row_factory = sqlite3.Row
        g.db.execute(
            """CREATE TABLE IF NOT EXISTS jobs (
                   id INTEGER PRIMARY KEY AUTOINCREMENT,
                   company TEXT NOT NULL,
                   role TEXT NOT NULL,
                   status TEXT NOT NULL,
                   applied_on TEXT NOT NULL
               )"""
        )
    return g.db


@app.teardown_appcontext
def close_db(_error):
    db = g.pop("db", None)
    if db is not None:
        db.close()


@app.get("/")
def index():
    selected = request.args.get("status", "")
    query, params = "SELECT * FROM jobs", ()
    if selected in STATUSES:
        query, params = query + " WHERE status = ?", (selected,)
    jobs = get_db().execute(query + " ORDER BY applied_on DESC, id DESC", params).fetchall()
    return render_template("index.html", jobs=jobs, statuses=STATUSES,
                           selected=selected, today=date.today().isoformat())


@app.post("/add")
def add():
    company = request.form.get("company", "").strip()
    role = request.form.get("role", "").strip()
    applied_on = request.form.get("applied_on") or date.today().isoformat()
    if not company or not role:
        abort(400, "Company and role are required.")
    db = get_db()
    db.execute("INSERT INTO jobs (company, role, status, applied_on) VALUES (?, ?, ?, ?)",
               (company, role, "Applied", applied_on))
    db.commit()
    return redirect(url_for("index"))


@app.post("/update/<int:job_id>")
def update(job_id):
    status = request.form.get("status")
    if status not in STATUSES:
        abort(400, "Unknown status.")
    db = get_db()
    db.execute("UPDATE jobs SET status = ? WHERE id = ?", (status, job_id))
    db.commit()
    return redirect(url_for("index"))


@app.post("/delete/<int:job_id>")
def delete(job_id):
    db = get_db()
    db.execute("DELETE FROM jobs WHERE id = ?", (job_id,))
    db.commit()
    return redirect(url_for("index"))


if __name__ == "__main__":
    app.run(debug=True)
