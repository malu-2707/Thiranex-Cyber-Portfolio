# Task-3: Phishing Email Detection Model

## Project Overview
A machine-learning-based phishing email detection system developed using Python and Scikit-learn. It identifies suspicious email messages and classifies them as Phishing or Legitimate.

## Technologies Used
- Python
- Pandas
- Scikit-learn
- TF-IDF Vectorization
- Logistic Regression
- Joblib

## Project Structure
```text
Task-3/
├── README.md
├── train_model.py
├── phishing_detector.py
├── requirements.txt
├── dataset/
├── model/
└── Screenshots/
```

## Model Performance
- Dataset records: 18,650
- Training/testing split: 80% / 20%
- Algorithm: Logistic Regression
- Feature extraction: TF-IDF
- Test accuracy: 96.54%

## Detection Results
- Phishing sample: Detected as PHISHING EMAIL (94.35% confidence).
- Legitimate sample: Detected as LEGITIMATE EMAIL (92.20% confidence).

## How to Run

Install dependencies:
```bash
pip install -r requirements.txt
```

Train the model:
```bash
python train_model.py
```

Run the detector:
```bash
python phishing_detector.py
```

## Note
This project is an educational demonstration. Predictions are based on learned text patterns and should not be treated as a guarantee that an email is safe or malicious.
