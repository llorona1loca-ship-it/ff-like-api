import json
import os
from flask import Flask, jsonify, request
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
CONFIG_DIR = os.path.join(BASE_DIR, "config", "config")


def get_region_config(region: str):
    region_key = (region or "br").strip().lower()
    files = {
        "br": "br_config.json",
        "ind": "ind_config.json",
        "europe": "europe_config.json",
        "eu": "europe_config.json",
    }
    path = os.path.join(CONFIG_DIR, files.get(region_key, "br_config.json"))
    if not os.path.exists(path):
        return None
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)


@app.route("/", methods=["GET"])
def index():
    return jsonify({"status": "ok", "api": "ff-like-api"})


@app.route("/like", methods=["GET"])
def like():
    uid = (request.args.get("uid") or "").strip()
    region = (request.args.get("region") or "br").strip().lower()

    if not uid or len(uid) < 5:
        return jsonify({"error": "uid inválido"}), 400

    config_data = get_region_config(region)
    return jsonify({
        "status": "ok",
        "uid": uid,
        "region": region,
        "config": config_data,
    })


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)
