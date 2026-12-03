
from flask import Flask, render_template, request, redirect, url_for, flash
import sqlite3
from pathlib import Path

app = Flask(__name__)
app.secret_key = "local-feedback-demo-key"

DB_PATH = Path(__file__).parent / "feedback.db"


def init_db():
    with sqlite3.connect(DB_PATH) as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS feedback (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                feedback TEXT NOT NULL
            )
        """)


@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        name = request.form.get("name", "").strip()
        feedback = request.form.get("feedback", "").strip()

        if not name or not feedback:
            flash("Please fill in both fields.", "error")
            return redirect(url_for("index"))

        with sqlite3.connect(DB_PATH) as conn:
            conn.execute(
                "INSERT INTO feedback (name, feedback) VALUES (?, ?)",
                (name, feedback)
            )

        flash("Thank you! Your feedback was submitted successfully.", "success")
        return redirect(url_for("index"))

    with sqlite3.connect(DB_PATH) as conn:
        records = conn.execute(
            "SELECT name, feedback FROM feedback ORDER BY id DESC"
        ).fetchall()

    return render_template("index.html", records=records)


if __name__ == "__main__":
    init_db()
    app.run(host="127.0.0.1", port=5000, debug=True)
