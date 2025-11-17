import tkinter as tk
import re

def check_password():
    """Check the entered password and display its strength and suggestions."""
    pwd = password_entry.get()
    reasons = []
    suggestions = []
    # Rule: minimum length
    if len(pwd) < 8:
        reasons.append("Password is too short (less than 8 characters).")
        suggestions.append("Use at least 8 characters.")
    # Rule: at least one uppercase letter
    if not re.search(r"[A-Z]", pwd):
        reasons.append("Missing an uppercase letter (A-Z).")
        suggestions.append("Include uppercase letters.")
    # Rule: at least one lowercase letter
    if not re.search(r"[a-z]", pwd):
        reasons.append("Missing a lowercase letter (a-z).")
        suggestions.append("Include lowercase letters.")
    # Rule: at least one digit
    if not re.search(r"[0-9]", pwd):
        reasons.append("Missing a digit (0-9).")
        suggestions.append("Include numerical digits.")
    # Rule: at least one special character
    if not re.search(r"[!@#$%^&*()_+]", pwd):
        reasons.append("Missing a special symbol (e.g. !@#$%).")
        suggestions.append("Include special characters.")
    # Determine strength category
    if reasons:
        # Some rules failed
        result = "Weak Password"
        suggestion_text = "\n".join(suggestions)
        color = "red"
    else:
        # All basic rules passed
        if len(pwd) >= 12:
            result = "Very Strong Password"
        else:
            result = "Strong Password"
        suggestion_text = "Your password is strong."
        color = "green"
    # Display results in the GUI
    result_label.config(text=result, fg=color)
    suggestion_label.config(text=suggestion_text)

def toggle_show():
    """Toggle the visibility of the password."""
    if show_var.get():
        password_entry.config(show="")
    else:
        password_entry.config(show="*")

# Set up the main window
root = tk.Tk()
root.title("Password Strength Checker")

# GUI layout: label, entry, button, and output labels
tk.Label(root, text="Enter Password:").pack(pady=5)
show_var = tk.BooleanVar()
password_entry = tk.Entry(root, textvariable=tk.StringVar(), show="*")
password_entry.pack(pady=5)
tk.Checkbutton(root, text="Show Password", variable=show_var, command=toggle_show).pack()

tk.Button(root, text="Check Password", command=check_password).pack(pady=5)

result_label = tk.Label(root, text="", font=("Helvetica", 12))
result_label.pack(pady=5)
suggestion_label = tk.Label(root, text="", justify=tk.LEFT)
suggestion_label.pack(pady=5)

root.mainloop()
