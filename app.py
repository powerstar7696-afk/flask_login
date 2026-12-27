
from flask import Flask, render_template, request, jsonify
import sqlite3

app = Flask(__name__)


def get_db_connection():

    connection = sqlite3.connect("login.db")

    connection.row_factory = sqlite3.Row

    return connection


@app.route("/")
def home():

    return render_template("login.html")


@app.route("/login", methods=["POST"])
def login():

    data = request.get_json()

    username = data.get("username")
    password = data.get("password")

    connection = get_db_connection()

    user = connection.execute(
        """
        SELECT id, username, email
        FROM users
        WHERE username = ? AND password = ?
        """,
        (username, password)
    ).fetchone()

    connection.close()

    if user:

        return jsonify({
            "status": "success",
            "message": "Login successful!",
            "user": {
                "id": user["id"],
                "username": user["username"],
                "email": user["email"]
            }
        })

    return jsonify({
        "status": "error",
        "message": "Invalid username or password"
    })


if __name__ == "__main__":

    app.run(debug=True)