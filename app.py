
from flask import Flask, jsonify
from flask_cors import CORS
from database import get_connection

app = Flask(__name__)
CORS(app)

@app.route("/")
def home():
    return "Portfolio Backend is Running!"

@app.route("/api/projects", methods=["GET"])
def get_projects():
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    try:
        cursor.execute("SELECT * FROM projects")
        projects = cursor.fetchall()
        return jsonify(projects)
    finally:
        cursor.close()
        conn.close()

@app.route("/api/projects/<int:project_id>", methods=["GET"])
def get_project(project_id):
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    try:
        cursor.execute(
            "SELECT * FROM projects WHERE project_id = %s",
            (project_id,)
        )

        project = cursor.fetchone()

        if project is None:
            return jsonify({"error": "Project not found"}), 404

        return jsonify(project)
    finally:
        cursor.close()
        conn.close()

if __name__ == "__main__":
    app.run(debug=True)
