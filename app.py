import os
from flask import Flask, jsonify, request
from flask_cors import CORS

app = Flask(__name__)
CORS(app)


@app.route("/", methods=["GET"])
def home():
    return jsonify({"status": "ok", "endpoint": "/like?uid=1234567890"})


    @app.route("/like", methods=["GET"])
    def like_endpoint():
        uid = "".join(ch for ch in (request.args.get("uid") or "") if ch.isdigit())
            if len(uid) < 5:
                    return jsonify({"success": False, "error": "UID inválido"}), 400

                        # Aquí conecta tu lógica/módulo de envío de likes usando cuentas de config/
                            return jsonify({
                                    "success": True,
                                            "uid": uid,
                                                    "message": "Endpoint /like listo; conecta aquí tu lógica de envío con cuentas guest."
                                                        })


                                                        if __name__ == "__main__":
                                                            port = int(os.environ.get("PORT", 5000))
                                                                app.run(host="0.0.0.0", port=port)
                                                                