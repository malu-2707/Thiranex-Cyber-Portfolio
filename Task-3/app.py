
from flask import Flask, render_template, request, jsonify
import joblib

from scipy.sparse import csr_matrix, hstack
from email_features import extract_features

app = Flask(__name__)

# Load trained components
model = joblib.load("model/phishing_model.pkl")
vectorizer = joblib.load("model/tfidf_vectorizer.pkl")
scaler = joblib.load("model/feature_scaler.pkl")


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/predict", methods=["POST"])
def predict():

    data = request.get_json(silent=True) or {}
    email_text = data.get("email", "").strip()

    if not email_text:
        return jsonify({
            "error": "Please enter email content."
        }), 400

    if len(email_text) > 50000:
        return jsonify({
            "error": "Email content is too long."
        }), 400

    # Extract text features
    text_features = vectorizer.transform([email_text])

    # Extract and scale additional features
    extra_features = extract_features(email_text)
    scaled_features = scaler.transform(extra_features)

    # Combine features
    combined_features = hstack([
        text_features,
        csr_matrix(scaled_features)
    ]).tocsr()

    # Predict email classification
    prediction = model.predict(combined_features)[0]
    probabilities = model.predict_proba(combined_features)[0]

    confidence = round(float(max(probabilities)) * 100, 2)

    if prediction == 1:
        result = "Phishing Email"
        status = "phishing"
    else:
        result = "Legitimate Email"
        status = "legitimate"

    return jsonify({
        "result": result,
        "status": status,
        "confidence": confidence
    })


if __name__ == "__main__":
    app.run(debug=True)
