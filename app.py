from flask import Flask, render_template, jsonify, request
import sqlite3
import os

app = Flask(__name__)

DATABASE = os.path.join(
    os.path.dirname(os.path.abspath(__file__)),
    "database.db"
)


def get_db():
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row
    return conn


def initialize_database():
    conn = get_db()

    conn.execute("""
        CREATE TABLE IF NOT EXISTS members (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            role TEXT NOT NULL,
            available BOOLEAN NOT NULL DEFAULT 0
        )
    """)

    count = conn.execute(
        "SELECT COUNT(*) FROM members"
    ).fetchone()[0]

    if count == 0:
        members = [
            ("Arun", "Team Leader", 1),
            ("Priya", "UI Designer", 1),
            ("Rahul", "Frontend Developer", 0),
            ("Anjali", "Backend Developer", 1),
            ("Vishnu", "Tester", 0),
            ("Meera", "Data Analyst", 1)
        ]

        conn.executemany(
            "INSERT INTO members (name, role, available) VALUES (?, ?, ?)",
            members
        )

    conn.commit()
    conn.close()


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/members", methods=["GET"])
def get_members():
    conn = get_db()

    members = conn.execute(
        "SELECT * FROM members"
    ).fetchall()

    conn.close()

    return jsonify([dict(member) for member in members])


@app.route("/members/<int:member_id>", methods=["PATCH"])
def update_member(member_id):
    data = request.get_json()

    if not isinstance(data, dict) or not isinstance(
        data.get("available"), bool
    ):
        return jsonify({"error": "Invalid availability value"}), 400

    conn = get_db()

    member = conn.execute(
        "SELECT * FROM members WHERE id = ?",
        (member_id,)
    ).fetchone()

    if member is None:
        conn.close()
        return jsonify({"error": "Member not found"}), 404

    conn.execute(
        "UPDATE members SET available = ? WHERE id = ?",
        (int(data["available"]), member_id)
    )

    conn.commit()
    conn.close()

    return jsonify({
        "id": member_id,
        "available": data["available"],
        "message": "Availability updated successfully"
    })


initialize_database()


if __name__ == "__main__":
    app.run(debug=True)
