
import joblib
import numpy as np

from scipy.sparse import csr_matrix, hstack
from email_features import extract_features

# Load trained components
model = joblib.load("model/phishing_model.pkl")
vectorizer = joblib.load("model/tfidf_vectorizer.pkl")
scaler = joblib.load("model/feature_scaler.pkl")

print("=" * 45)
print("       PHISHGUARD - EMAIL DETECTOR")
print("=" * 45)

email_text = input("\nPaste your email content:\n\n")

if not email_text.strip():
    print("\nError: Email content cannot be empty.")
    raise SystemExit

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

# Predict
prediction = model.predict(combined_features)[0]
probabilities = model.predict_proba(combined_features)[0]

confidence = round(float(max(probabilities)) * 100, 2)

print("\n" + "=" * 45)

if prediction == 1:
    print("RESULT: PHISHING EMAIL")
    print("Warning: Suspicious email patterns detected.")
else:
    print("RESULT: LEGITIMATE EMAIL")
    print("The model classified this email as safe.")

print("Confidence:", confidence, "%")
print("=" * 45)
