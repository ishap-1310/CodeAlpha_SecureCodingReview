import tkinter as tk
from tkinter import filedialog, scrolledtext, messagebox
import subprocess
import re
import os

# -------- Manual Security Checks --------
def manual_security_check(code):
    issues = []

    patterns = {
        "Hardcoded Password": r'password\s*=\s*["\'].*["\']',
        "SQL Injection Risk": r'execute\(".*\+.*"\)',
        "Use of eval()": r'eval\(',
        "Use of exec()": r'exec\(',
        "Weak Random": r'random\.random\(',
        "OS Command Injection": r'os\.system\('
    }

    for issue, pattern in patterns.items():
        if re.search(pattern, code):
            issues.append(issue)

    return issues


# -------- Bandit Scan --------
def run_bandit(file_path):
    try:
        result = subprocess.run(
            ["bandit", "-r", file_path],
            capture_output=True,
            text=True
        )
        return result.stdout
    except Exception as e:
        return str(e)


# -------- Browse File --------
def browse_file():
    file_path = filedialog.askopenfilename(
        filetypes=[("Python Files", "*.py")]
    )
    entry_path.delete(0, tk.END)
    entry_path.insert(0, file_path)


# -------- Start Scan --------
def start_scan():
    file_path = entry_path.get()

    if not file_path:
        messagebox.showerror("Error", "Please select a file!")
        return

    with open(file_path, 'r') as file:
        code = file.read()

    output_text.delete(1.0, tk.END)

    # Manual Scan
    manual_issues = manual_security_check(code)
    output_text.insert(tk.END, "Manual Inspection Results:\n")

    if manual_issues:
        for issue in manual_issues:
            output_text.insert(tk.END, f"[!] {issue}\n")
    else:
        output_text.insert(tk.END, "No manual vulnerabilities found.\n")

    output_text.insert(tk.END, "\nRunning Bandit Scan...\n")

    # Bandit Scan
    bandit_output = run_bandit(file_path)
    output_text.insert(tk.END, bandit_output)

    recommendations()

# -------- Recommendations --------
def recommendations():
    output_text.insert(tk.END, "\nRecommendations:\n")
    output_text.insert(tk.END,
    """
• Avoid hardcoded credentials
• Use parameterized SQL queries
• Do not use eval() or exec()
• Use secure random module
• Validate user inputs
• Use proper authentication
• Follow OWASP secure coding practices
""")

# -------- GUI --------
root = tk.Tk()
root.title("Secure Coding Review Tool")
root.geometry("800x600")

tk.Label(root, text="Select Python File for Security Audit").pack()

entry_path = tk.Entry(root, width=60)
entry_path.pack()

tk.Button(root, text="Browse File", command=browse_file).pack()

tk.Button(root, text="Start Security Review", command=start_scan).pack()

output_text = scrolledtext.ScrolledText(root, width=100, height=30)
output_text.pack()

root.mainloop()