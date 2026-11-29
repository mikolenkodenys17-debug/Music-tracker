from flask_cors import CORS
from flask import Flask, request, jsonify
import storage
from logic import add_record, find_records, delete_record, report

app = Flask("Music Tracker")
CORS(app, origins=["http://127.0.0.1:8080"
storage.init_db()

@app.get("/")
def home():
    return {"status": "Music Tracker is running"}

@app.get("/tracks")
def tracks():
    query = request.args.get("q", "")
    return jsonify(find_records(query))

@app.post("/tracks")
def create_track():
    try:
        data = request.get_json(silent=True)

        if not isinstance(data, dict):
            raise ValueError("Invalid JSON")

        record = add_record(
            data["title"],
            data["artist"],
            data["genre"],
            data["duration"]
        )
        return jsonify(record), 201

    except (ValueError, KeyError, TypeError, AttributeError):
        return jsonify({"error": "Invalid track data"}), 400

@app.delete("/tracks/<int:track_id>")
def remove_track(track_id):
    if delete_record(track_id):
        return jsonify({"message": "Track deleted"})

    return jsonify({"error": "Track not found"}), 404

@app.get("/report")
def statistics():
    return jsonify(report())

