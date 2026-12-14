from flask import Flask, request, jsonify, render_template
import sqlite3

app = Flask(__name__)

def get_db_connection():
    conn = sqlite3.connect("notes.db")
    conn.row_factory = sqlite3.Row
    return conn

# Home page
@app.route("/")
def home():
    return render_template("index.html")
    
# API to save a note
@app.route("/notes", methods=["POST"])
def add_note():
    data = request.get_json()

    if not data or not data.get("text", "").strip():
        return jsonify({"error": "Note cannot be empty"}), 400

    conn = get_db_connection()
    conn.execute(
        "INSERT INTO notes (text) VALUES (?)",
        (data["text"].strip(),)
    )
    conn.commit()
    conn.close()

    return jsonify({"message": "Note saved successfully!"}), 201

# API to display all notes
@app.route("/notes", methods=["GET"])
def get_notes():
    conn = get_db_connection()

    notes = conn.execute(
        "SELECT * FROM notes ORDER BY created_at DESC, id DESC"
    ).fetchall()

    conn.close()

    return jsonify([dict(note) for note in notes])

if __name__ == "__main__":
    app.run(debug=True)
