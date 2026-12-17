# Password Strength Analyzer

## Project Overview
A web-based Password Strength Analyzer developed using Python Flask, HTML, CSS, and JavaScript.

The application evaluates password strength and provides suggestions to improve password security.

## Features
- Password strength evaluation
- Password length validation
- Uppercase and lowercase detection
- Number and special character detection
- Common password detection
- Weak, Medium, and Strong classification
- Secure random password generation
- Show and Hide password functionality
- Password improvement suggestions

## Technologies Used
- Python 3.14
- Flask
- HTML5
- CSS3
- JavaScript

## Project Structure
```text
Task-1/
├── app.py
├── password_analyzer.py
├── requirements.txt
├── README.md
├── templates/
│   └── index.html
├── static/
│   ├── style.css
│   └── script.js
└── Screenshots/
```

## How to Run

1. Install Python 3.14.
2. Install Flask:
   `python -m pip install Flask`
3. Open the Task-1 directory.
4. Run:
   `python app.py`
5. Open:
   `http://127.0.0.1:5000`

## Security Notes
- Uses Python's `secrets` module for password generation.
- Does not intentionally store submitted passwords.
- Password analysis uses basic heuristic checks.
- This project is intended for educational purposes.

## Internship
**Organization:** Thiranex  
**Project:** Task-1 – Password Strength Analyzer
