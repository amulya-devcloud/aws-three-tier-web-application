from flask import Flask, request, jsonify
import pymysql
import os
import re

app = Flask(__name__)
def is_valid_email(email):
    pattern = r"^[A-Za-z0-9._%+-]+@[A-Za-z0-9-]+(\.[A-Za-z0-9-]+)*\.[A-Za-z]{2,}$"
    return re.fullmatch(pattern, email) is not None

def get_db():
    return pymysql.connect(
        host=os.environ["MYSQL_HOST"],
        user=os.environ["MYSQL_USER"],
        password=os.environ["MYSQL_PASSWORD"],
        database=os.environ["MYSQL_DB"],
        cursorclass=pymysql.cursors.DictCursor,
        autocommit=True
    )

with get_db() as conn:
    with conn.cursor() as cursor:
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS users (
                id INT AUTO_INCREMENT PRIMARY KEY,
                name VARCHAR(100) NOT NULL,
                email VARCHAR(255) NOT NULL
            )
        """)

@app.route("/")
def home():
    return jsonify({"message": "Application Server Running"})

@app.route("/health")
def health():
    return jsonify({"status": "healthy"})

@app.route("/users", methods=["GET"])
def get_users():
    with get_db() as conn:
        with conn.cursor() as cursor:
            cursor.execute("SELECT * FROM users")
            users = cursor.fetchall()
    return jsonify(users)

@app.route("/users", methods=["POST"])
def add_user():
    data = request.get_json()

    if not data or not data.get("name") or not data.get("email"):
          return jsonify({"error": "Name and email required"}), 400

    email = data["email"].strip()

    if not is_valid_email(email):
          return jsonify({"error": "Enter a valid email address"}), 400

    with get_db() as conn:
        with conn.cursor() as cursor:
            cursor.execute(
                "INSERT INTO users (name, email) VALUES (%s, %s)",
                (data["name"], email)
            )
            user_id = cursor.lastrowid

    return jsonify({"message": "User added", "id": user_id}), 201

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)