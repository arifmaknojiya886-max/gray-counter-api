from flask import Flask, request, jsonify
import json
import os
from datetime import datetime, timedelta

app = Flask(__name__)
FILE = "gray_data.json"

def load_data():
    if not os.path.exists(FILE):
        return {}
    try:
        with open(FILE, "r") as f:
            return json.load(f)
    except:
        return {}

def save_data(data):
    with open(FILE, "w") as f:
        json.dump(data, f)

@app.route("/")
def home():
    return jsonify({"status": "Gray Counter API ONLINE", "message": "API chal rahi hai"})

@app.route("/add", methods=["POST"])
def add_count():
    data = load_data()
    today = datetime.now().strftime("%Y-%m-%d")
    req = request.get_json(silent=True) or {}
    add = int(req.get("count", 1))
    if today not in data:
        data[today] = 0
    data[today] += add
    save_data(data)
    return jsonify({"success": True, "today": today, "today_count": data[today], "added": add})

@app.route("/today", methods=["GET"])
def get_today():
    data = load_data()
    today = datetime.now().strftime("%Y-%m-%d")
    return jsonify({"date": today, "count": data.get(today, 0)})

@app.route("/weekly", methods=["GET"])
def get_weekly():
    data = load_data()
    today = datetime.now()
    start = today - timedelta(days=today.weekday())
    total = 0
    details = {}
    for i in range(7):
        d = (start + timedelta(days=i)).strftime("%Y-%m-%d")
        c = data.get(d, 0)
        details[d] = c
        total += c
    return jsonify({"week_start": start.strftime("%Y-%m-%d"), "week_total": total, "details": details})

@app.route("/all", methods=["GET"])
def get_all():
    data = load_data()
    total = sum(data.values())
    return jsonify({"total_all_time": total, "all_data": data})

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)
