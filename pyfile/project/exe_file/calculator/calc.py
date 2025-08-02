import tkinter as tk
import math
import re

def press(num):
    current = entry.get()
    entry.delete(0, tk.END)
    entry.insert(0, current + str(num))

def clear():
    entry.delete(0, tk.END)
    result_label.config(text="")

def calculate():
    try:
        expr = entry.get().strip()

        # Handle factorial (e.g., "5!")
        if "!" in expr:
            match = re.match(r'^(\d+)!$', expr)
            if match:
                num = int(match.group(1))
                result = math.factorial(num)
            else:
                raise ValueError("Invalid factorial expression")
        else:
            result = eval(expr)  # Basic expression evaluator

        result_label.config(text=f"Result: {result}")
    except:
        result_label.config(text="Invalid input!")

root = tk.Tk()
root.title("Smart Calculator")
root.geometry("300x420")
#root.iconbitmap("in.ico") # 👈 Set your icon here

entry = tk.Entry(root, font=('Arial', 16), width=20, justify='right')
entry.grid(row=0, column=0, columnspan=4, padx=10, pady=10)

# Number buttons
buttons = [
    ('1',1,0), ('2',1,1), ('3',1,2),
    ('4',2,0), ('5',2,1), ('6',2,2),
    ('7',3,0), ('8',3,1), ('9',3,2),
    ('0',4,0)
]
for (text, row, col) in buttons:
    tk.Button(root, text=text, width=5, height=2, font=('Arial', 14),
              command=lambda t=text: press(t)).grid(row=row, column=col)

# Operator buttons
ops = [
    ('+',1,3), ('-',2,3), ('*',3,3),
    ('/',4,3), ('^',5,0), ('!',5,1),
    (',',4,1), ('.',4,2)
]
for (text, row, col) in ops:
    cmd = lambda t=text: press("**" if t=="^" else t)
    tk.Button(root, text=text, width=5, height=2, font=('Arial', 14),
              command=cmd).grid(row=row, column=col)

# Clear and Result buttons
tk.Button(root, text="Clear", width=11, height=2, font=('Arial', 14),
          command=clear).grid(row=5, column=2, columnspan=2)

tk.Button(root, text="Result", width=24, height=2, font=('Arial', 14),
          command=calculate).grid(row=6, column=0, columnspan=4, pady=10)

result_label = tk.Label(root, text="", font=('Arial', 14), fg="blue")
result_label.grid(row=7, column=0, columnspan=4)

root.mainloop()
