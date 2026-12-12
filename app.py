                                                              import json
                                                              import os
                                                              from flask import Flask, jsonify, request
                                                              from flask_cors import CORS

                                                              app = Flask(__name__)
                                                              CORS(app)

                                                              BASE_DIR = os.path.dirname(os.path.abspath(__file__))
                                                              CONFIG_DIR = os.path.join(BASE_DIR, "config")


                                                              def load_region_config(region: str):
                                                                  region_clean = (region or "br").strip().lower()
                                                                      mapping = {
                                                                              "br": "br_config.json",
                                                                                      "ind": "ind_config.json",
                                                                                              "europe": "europe_config.json",
                                                                                                      "eu": "europe_config.json",
                                                                                                          }
                                                                                                              filename = mapping.get(region_clean, "br_config.json")
                                                                                                                  filepath = os.path.join(CONFIG_DIR, filename)

                                                                                                                      if not os.path.exists(filepath):
                                                                                                                              return []

                                                                                                                                  with open(filepath, "r", encoding="utf-8") as f:
                                                                                                                                          data = json.load(f)
                                                                                                                                              return data if isinstance(data, list) else []


                                                                                                                                              @app.route("/", methods=["GET"])
                                                                                                                                              def home():
                                                                                                                                                  return jsonify({
                                                                                                                                                          "status": "ok",
                                                                                                                                                                  "service": "ff-like-api",
                                                                                                                                                                          "endpoints": ["/", "/like?uid=<uid>&region=br"]
                                                                                                                                                                              }), 200


                                                                                                                                                                              @app.route("/like", methods=["GET"])
                                                                                                                                                                              def like_endpoint():
                                                                                                                                                                                  uid = (request.args.get("uid") or "").strip()
                                                                                                                                                                                      region = (request.args.get("region") or "br").strip().lower()

                                                                                                                                                                                          if not uid:
                                                                                                                                                                                                  return jsonify({
                                                                                                                                                                                                              "error": "El parámetro 'uid' es obligatorio."
                                                                                                                                                                                                                      }), 400

                                                                                                                                                                                                                          if len(uid) < 5:
                                                                                                                                                                                                                                  return jsonify({
                                                                                                                                                                                                                                              "error": "El 'uid' debe tener al menos 5 caracteres."
                                                                                                                                                                                                                                                      }), 400

                                                                                                                                                                                                                                                          config_entries = load_region_config(region)

                                                                                                                                                                                                                                                              return jsonify({
                                                                                                                                                                                                                                                                      "status": "success",
                                                                                                                                                                                                                                                                              "uid": uid,
                                                                                                                                                                                                                                                                                      "region": region,
                                                                                                                                                                                                                                                                                              "config_count": len(config_entries)
                                                                                                                                                                                                                                                                                                  }), 200


                                                                                                                                                                                                                                                                                                  if __name__ == "__main__":
                                                                                                                                                                                                                                                                                                      port = int(os.environ.get("PORT", 5000))
                                                                                                                                                                                                                                                                                                          app.run(host="0.0.0.0", port=port)
                                                                                                                                                                                                                                                                                                          