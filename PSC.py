import tkinter as tk

def check_strength():
    pwd = entry.get()
    length = len(pwd)

    if length == 0:
        result_var.set("Enter a password first.")
    elif length < 5:
        result_var.set("Strength: Weak")
    elif length < 9:
        result_var.set("Strength: Medium")
    else:
        result_var.set("Strength: Strong")

root = tk.Tk()
root.title("Password Strength Checker")
root.geometry("320x200")

tk.Label(root, text="Enter Password:").pack(pady=5)
entry = tk.Entry(root, show="*")
entry.pack()

tk.Button(root, text="Check Strength", command=check_strength).pack(pady=10)

result_var = tk.StringVar()
tk.Label(root, textvariable=result_var, font=("Arial", 12)).pack(pady=10)

root.mainloop()