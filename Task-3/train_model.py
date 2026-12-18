
import os
import pandas as pd
import joblib
import numpy as np

from scipy.sparse import csr_matrix, hstack
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import (
    accuracy_score,
    classification_report,
    confusion_matrix
)

from email_features import extract_features

# Paths
DATASET_PATH = "dataset/Phishing_Email.csv"
MODEL_DIR = "model"

os.makedirs(MODEL_DIR, exist_ok=True)

# 1. Load dataset
print("Loading dataset...")

df = pd.read_csv(DATASET_PATH)

df = df[["Email Text", "Email Type"]].dropna()

df["Email Text"] = df["Email Text"].astype(str).str.strip()
df["Email Type"] = df["Email Type"].str.strip().str.lower()

df = df[
    (df["Email Text"] != "") &
    (df["Email Type"].isin(["phishing email", "safe email"]))
]

X = df["Email Text"]
y = df["Email Type"].map({
    "safe email": 0,
    "phishing email": 1
})

print("Total emails:", len(df))

# 2. Split dataset
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42,
    stratify=y
)

# 3. Extract TF-IDF features
print("\nExtracting TF-IDF features...")

vectorizer = TfidfVectorizer(
    stop_words="english",
    max_features=10000,
    ngram_range=(1, 2),
    sublinear_tf=True
)

X_train_text = vectorizer.fit_transform(X_train)
X_test_text = vectorizer.transform(X_test)

# 4. Extract additional email features
print("Extracting URL and keyword features...")

X_train_extra = np.vstack([
    extract_features(text).ravel()
    for text in X_train
])

X_test_extra = np.vstack([
    extract_features(text).ravel()
    for text in X_test
])

# 5. Scale numerical features
print("Scaling additional features...")

scaler = StandardScaler()

X_train_scaled = scaler.fit_transform(X_train_extra)
X_test_scaled = scaler.transform(X_test_extra)

# 6. Combine features
X_train_final = hstack([
    X_train_text,
    csr_matrix(X_train_scaled)
]).tocsr()

X_test_final = hstack([
    X_test_text,
    csr_matrix(X_test_scaled)
]).tocsr()

# 7. Train model
print("\nTraining phishing detection model...")

model = LogisticRegression(
    max_iter=3000,
    solver="lbfgs",
    random_state=42
)

model.fit(X_train_final, y_train)

# 8. Evaluate model
print("\nEvaluating model...")

predictions = model.predict(X_test_final)

accuracy = accuracy_score(y_test, predictions)

print("\nModel Accuracy:", round(accuracy * 100, 2), "%")

print("\nClassification Report:")

print(classification_report(
    y_test,
    predictions,
    target_names=["Safe", "Phishing"]
))

print("\nConfusion Matrix:")

print(confusion_matrix(y_test, predictions))

# 9. Save model components
print("\nSaving trained components...")

joblib.dump(model, os.path.join(MODEL_DIR, "phishing_model.pkl"))
joblib.dump(vectorizer, os.path.join(MODEL_DIR, "tfidf_vectorizer.pkl"))
joblib.dump(scaler, os.path.join(MODEL_DIR, "feature_scaler.pkl"))

print("\nModel, vectorizer and scaler saved successfully!")
