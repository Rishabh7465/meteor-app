from flask import Flask, jsonify, request

app = Flask(__name__)


@app.after_request
def after_request(response):
    response.headers.add("Access-Control-Allow-Origin", "*")
    response.headers.add("Access-Control-Allow-Headers", "Content-Type")
    response.headers.add("Access-Control-Allow-Methods", "GET, POST, OPTIONS")
    return response


@app.route("/", methods=["GET"])
def home():
    return jsonify({"message": "Flask backend is running"})


@app.route("/submit", methods=["POST", "OPTIONS"])
def submit_form():
    if request.method == "OPTIONS":
        return jsonify({}), 200

    payload = request.get_json(silent=True) or {}
    name = payload.get("name", "")
    email = payload.get("email", "")
    message = payload.get("message", "")

    return jsonify({
        "message": f"Thanks {name}! Your message was received.",
        "email": email,
        "message": message,
    })


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
