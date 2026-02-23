# CodeAlpha_SecureCodingReview
# 🔐 Secure Coding Review Tool (GUI)

## 📌 Internship Task - CodeAlpha

This project is a GUI-based Secure Coding Review Tool developed using Python.  
It performs static security analysis on Python source code to detect common vulnerabilities and provides remediation suggestions.

---

## 🚀 Features

- Upload Python source code file
- Perform static security analysis
- Detect common vulnerabilities
- Manual inspection using pattern matching
- Security recommendations
- User-friendly GUI interface

---

## 🛠️ Technologies Used

- Python
- Tkinter (GUI)
- Bandit Static Analyzer

---

## 🔍 Vulnerabilities Detected

- Hardcoded Credentials
- SQL Injection Risk
- Use of eval() / exec()
- Weak Random Functions
- OS Command Injection

---

## ✅ Best Practices Suggested

- Avoid hardcoded secrets
- Use parameterized SQL queries
- Validate user inputs
- Avoid unsafe functions
- Follow secure coding standards

---

## ▶️ How to Run

Install required library:

## python -m pip install bandit

Run the tool:
python secure_code_review_gui.py

---

## 📷 Output

The tool displays:
- Detected vulnerabilities
- Static analysis results
- Security recommendations

---

## 👩‍💻 Developed By

Isha Patel  
CodeAlpha Internship Project
