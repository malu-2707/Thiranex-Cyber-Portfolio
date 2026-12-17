
from flask import Flask, render_template, request, jsonify
from password_analyzer import analyze_password, generate_password

app = Flask(__name__)


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/analyze", methods=["POST"])
def analyze():
    data = request.get_json(silent=True) or {}
    password = data.get("password", "")

    if not isinstance(password, str):
        return jsonify({"error": "Invalid password input."}), 400

    if len(password) > 1024:
        return jsonify({"error": "Password is too long."}), 400

    if not password:
        return jsonify({"error": "Please enter a password."}), 400

    result = analyze_password(password)
    return jsonify(result)


@app.route("/generate", methods=["GET"])
def generate():
    password = generate_password()
    return jsonify({"password": password})


if __name__ == "__main__":
    app.run(
        host="127.0.0.1",
        port=5000,
        debug=False
    )
