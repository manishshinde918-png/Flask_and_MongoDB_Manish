import json
import os
from pathlib import Path

from dotenv import load_dotenv
from flask import Flask, jsonify, render_template, request, redirect, url_for
from pymongo import MongoClient
from pymongo.errors import PyMongoError

load_dotenv()

app = Flask(__name__)
DATA_FILE = Path(__file__).parent / "data.json"

# Connect to MongoDB Atlas only when a connection string is configured.
client = None
collection = None
mongo_uri = os.getenv("MONGO_URI")
if mongo_uri:
    client = MongoClient(mongo_uri, serverSelectionTimeoutMS=5000)
    db = client[os.getenv("MONGO_DB", "flask_assignment")]
    collection = db[os.getenv("MONGO_COLLECTION", "submissions")]


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/api")
def api():
    """Read the JSON list from data.json and return it as an API response."""
    try:
        with DATA_FILE.open("r", encoding="utf-8") as file:
            data = json.load(file)
        if not isinstance(data, list):
            return jsonify({"error": "Backend data must be a JSON list"}), 500
        return jsonify(data)
    except (OSError, json.JSONDecodeError) as error:
        return jsonify({"error": str(error)}), 500


@app.route("/submit", methods=["POST"])
def submit():
    name = request.form.get("name", "").strip()
    email = request.form.get("email", "").strip()
    message = request.form.get("message", "").strip()

    if not name or not email or not message:
        return render_template(
            "index.html", error="Please complete all fields.",
            name=name, email=email, message=message
        ), 400

    if collection is None:
        return render_template(
            "index.html",
            error="MongoDB is not configured. Add your Atlas connection string to the .env file.",
            name=name, email=email, message=message
        ), 500

    try:
        # Confirm the Atlas server is reachable before inserting.
        client.admin.command("ping")
        collection.insert_one({"name": name, "email": email, "message": message})
        return redirect(url_for("success"))
    except PyMongoError as error:
        return render_template(
            "index.html", error=f"Could not save data: {error}",
            name=name, email=email, message=message
        ), 500


@app.route("/success")
def success():
    return render_template("success.html")


if __name__ == "__main__":
    app.run(debug=True)
