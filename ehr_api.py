# ehr_api.py - simple Flask app to emulate EHR booking endpoints
from flask import Flask, request, jsonify
from datetime import datetime, timedelta
import uuid

app = Flask(__name__)

# in-memory store
APPOINTMENTS = {}

@app.route("/book_appointment", methods=["POST"])
def book_appointment():
    data = request.get_json() or {}
    # Very simple booking logic: assign appointment 48 hours from now
    appt_time = (datetime.utcnow() + timedelta(days=2)).isoformat()
    appt_id = str(uuid.uuid4())[:8]
    APPOINTMENTS[appt_id] = {**data, "appointment_time": appt_time, "appointment_id": appt_id}
    return jsonify({"appointment_id": appt_id, "appointment_time": appt_time}), 201

@app.route("/cancel_appointment", methods=["POST"])
def cancel_appointment():
    data = request.get_json() or {}
    appt_id = data.get("appointment_id")
    if not appt_id or appt_id not in APPOINTMENTS:
        return jsonify({"error":"not found"}), 404
    del APPOINTMENTS[appt_id]
    return jsonify({"status":"cancelled", "appointment_id": appt_id}), 200

@app.route("/appointments", methods=["GET"])
def list_appointments():
    return jsonify(list(APPOINTMENTS.values())), 200

if __name__ == "__main__":
    app.run(port=5001, debug=True)
