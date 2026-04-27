from flask import Flask, render_template, request, jsonify
from datetime import datetime
import os
import uuid

app = Flask(__name__)

# In-memory database
leaderboard = []


def get_sorted_leaderboard():
    return sorted(leaderboard, key=lambda x: (-x["votes"], x["created_at"]))


@app.route("/")
def index():
    return render_template("index.html", items=get_sorted_leaderboard())


@app.route("/api/leaderboard")
def get_leaderboard():
    return render_template("partials/leaderboard.html", items=get_sorted_leaderboard())


@app.route("/api/items", methods=["POST"])
def add_item():
    data = request.form
    name = data.get("name", "").strip()

    if not name:
        return "<div class='text-red-400 text-sm mt-2'>Please enter a valid name.</div>", 400

    item = {
        "id": str(uuid.uuid4()),
        "name": name,
        "votes": 0,
        "created_at": datetime.now(),
    }
    leaderboard.append(item)

    return render_template("partials/leaderboard.html", items=get_sorted_leaderboard())


@app.route("/api/items/<item_id>/upvote", methods=["POST"])
def upvote_item(item_id):
    for item in leaderboard:
        if item["id"] == item_id:
            item["votes"] += 1
            break
    return render_template("partials/leaderboard.html", items=get_sorted_leaderboard())


if __name__ == "__main__":
    port = int(os.environ.get("PORT", "8000"))
    app.run(debug=True, host="0.0.0.0", port=port)
