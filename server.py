from flask import Flask, request, jsonify, send_from_directory
import sqlite3
import os
from flask_cors import CORS
from datetime import datetime

app = Flask(__name__)
CORS(app)

# Database path
DB_PATH = os.path.join(os.path.dirname(__file__), "hospital.db")

# Serve hospital website
@app.route("/")
def home():
    return send_from_directory("hospital_demo", "index.html")

@app.route("/<path:path>")
def serve_files(path):
    return send_from_directory("hospital_demo", path)

# Fetch all patients
@app.route("/get_patients", methods=["GET"])
def get_patients():
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute("SELECT * FROM patients")
    rows = c.fetchall()
    conn.close()

    patients = []
    for r in rows:
        patients.append({
            "id": r[0],
            "name": r[1],
            "diagnosis": r[2],
            "device": r[3],
            "record_modified_at": r[4]
        })
    return jsonify(patients)

# Update patient record
@app.route("/update_patient", methods=["POST"])
def update_patient():
    data = request.json
    patient_id = data["id"]
    diagnosis = data["diagnosis"]

    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute("""
        UPDATE patients
        SET diagnosis=?, record_modified_at=?
        WHERE id=?
    """, (diagnosis, datetime.now().strftime("%Y-%m-%d %H:%M"), patient_id))
    conn.commit()
    conn.close()

    return jsonify({"status": "success"})

if __name__ == "__main__":
    app.run(debug=True)