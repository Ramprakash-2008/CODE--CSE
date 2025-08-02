import tkinter as tk

def is_prime(n):
    if n <= 1:
        return False
    if n == 2:
        return True
    if n % 2 == 0:
        return False
    for i in range(3, n):
        if n % i == 0:
            return False
    return True

def check_prime():
    try:
        num = int(entry.get())
        if is_prime(num):
            result_label.config(text=f"{num} is a Prime number", fg="green")
        else:
            result_label.config(text=f"{num} is NOT a Prime number", fg="red")
    except ValueError:
        result_label.config(text="Invalid input! Enter an integer", fg="orange")

# GUI setup
root = tk.Tk()
root.title("Prime Number Checker")
root.geometry("300x180")

tk.Label(root, text="Enter a number:").pack(pady=10)
entry = tk.Entry(root)
entry.pack()

tk.Button(root, text="Check Prime", command=check_prime).pack(pady=10)

result_label = tk.Label(root, text="", font=('Arial', 12))
result_label.pack()

root.mainloop()
