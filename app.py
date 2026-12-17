from flask import Flask, request, jsonify, render_template
from database import get_connection, init_db
import sqlite3

app = Flask(__name__)
init_db()

@app.route("/", methods=["GET"])
def home():
    return render_template("dashboard.html")

COLLEGES = [
    # CSE (Computer Science & Engineering)
    {"name": "COEP Technological University, Pune", "branch": "CSE", "min_marks": 96},
    {"name": "VJTI, Mumbai", "branch": "CSE", "min_marks": 95},
    {"name": "PICT, Pune", "branch": "CSE", "min_marks": 92},
    {"name": "VIT, Pune", "branch": "CSE", "min_marks": 88},
    {"name": "PCCOE, Pune", "branch": "CSE", "min_marks": 84},
    {"name": "Walchand College of Engineering, Sangli", "branch": "CSE", "min_marks": 82},
    {"name": "SVERI's College of Engineering, Pandharpur", "branch": "CSE", "min_marks": 68},

    # IT (Information Technology)
    {"name": "PICT, Pune", "branch": "IT", "min_marks": 90},
    {"name": "VIT, Pune", "branch": "IT", "min_marks": 86},
    {"name": "PCCOE, Pune", "branch": "IT", "min_marks": 82},
    {"name": "MIT Academy of Engineering, Pune", "branch": "IT", "min_marks": 76},
    {"name": "Sinhgad College of Engineering, Pune", "branch": "IT", "min_marks": 70},

    # ENTC (Electronics & Telecommunication)
    {"name": "COEP Technological University, Pune", "branch": "ENTC", "min_marks": 93},
    {"name": "PICT, Pune", "branch": "ENTC", "min_marks": 87},
    {"name": "VIT, Pune", "branch": "ENTC", "min_marks": 82},
    {"name": "MIT Academy of Engineering, Pune", "branch": "ENTC", "min_marks": 75},
    {"name": "SVERI's College of Engineering, Pandharpur", "branch": "ENTC", "min_marks": 60},

    # MECH (Mechanical Engineering)
    {"name": "COEP Technological University, Pune", "branch": "MECH", "min_marks": 90},
    {"name": "Walchand College of Engineering, Sangli", "branch": "MECH", "min_marks": 80},
    {"name": "VIT, Pune", "branch": "MECH", "min_marks": 76},
    {"name": "KIT's College of Engineering, Kolhapur", "branch": "MECH", "min_marks": 68},
    {"name": "SVERI's College of Engineering, Pandharpur", "branch": "MECH", "min_marks": 55},

    # CIVIL (Civil Engineering)
    {"name": "COEP Technological University, Pune", "branch": "CIVIL", "min_marks": 88},
    {"name": "Walchand College of Engineering, Sangli", "branch": "CIVIL", "min_marks": 78},
    {"name": "Government College of Engineering, Karad", "branch": "CIVIL", "min_marks": 72},
    {"name": "SVERI's College of Engineering, Pandharpur", "branch": "CIVIL", "min_marks": 50},
]


@app.route("/register", methods=["POST"])
def register():
    data = request.get_json() or {}
    name = data.get("name", "").strip()
    email = data.get("email", "").strip()
    password = data.get("password", "").strip()

    if not name or not email or not password:
        return jsonify({"error": "All fields are required"}), 400

    try:
        conn = get_connection()
        conn.execute(
            "INSERT INTO users (name, email, password) VALUES (?, ?, ?)",
            (name, email, password),
        )
        conn.commit()
        conn.close()
        return jsonify({"message": "User registered successfully"}), 201
    except sqlite3.IntegrityError:
        return jsonify({"error": "Email already exists"}), 400

@app.route("/login", methods=["POST"])
def login():
    data = request.get_json() or {}
    email = data.get("email", "").strip()
    password = data.get("password", "").strip()

    conn = get_connection()
    user = conn.execute(
        "SELECT * FROM users WHERE email = ? AND password = ?",
        (email, password),
    ).fetchone()
    conn.close()

    if user:
        return jsonify({"message": "Login successful", "user": user["name"]}), 200
    return jsonify({"error": "Invalid email or password"}), 401

@app.route("/recommend", methods=["POST"])
def recommend():
    data = request.get_json() or {}
    email = data.get("email", "").strip()
    branch = data.get("branch", "").strip().upper()
    marks = data.get("marks")

    if not email or not branch or marks is None or str(marks).strip() == "":
        return jsonify({"error": "email, branch, and marks are required"}), 400

    try:
        marks = float(marks)
    except ValueError:
        return jsonify({"error": "marks must be a number"}), 400

    matched = [
        c["name"] for c in COLLEGES
        if c["branch"] == branch and marks >= c["min_marks"]
    ]

    conn = get_connection()
    conn.execute(
        "INSERT INTO recommendations (user_email, marks, branch, recommended_colleges) VALUES (?, ?, ?, ?)",
        (email, marks, branch, ", ".join(matched) if matched else "None"),
    )
    conn.commit()
    conn.close()

    return jsonify({"recommended_colleges": matched, "count": len(matched)}), 200

@app.route("/history", methods=["GET"])
def history():
    conn = get_connection()
    rows = conn.execute(
        "SELECT user_email, marks, branch, recommended_colleges FROM recommendations ORDER BY id DESC LIMIT 5"
    ).fetchall()
    conn.close()
    return jsonify([dict(row) for row in rows]), 200

if __name__ == "__main__":
    app.run(debug=True)
