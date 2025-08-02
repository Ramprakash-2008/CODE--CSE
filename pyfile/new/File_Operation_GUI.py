import tkinter as tk
from tkinter import filedialog, simpledialog, messagebox
import os
import shutil

# --- Functional Handlers ---

def create_file():
    filename = filedialog.asksaveasfilename(title="Create File")
    if filename:
        open(filename, 'w').close()
        messagebox.showinfo("Success", f"Created: {filename}")

def write_file():
    filename = filedialog.askopenfilename(title="Select File to Write")
    if filename:
        text = simpledialog.askstring("Write", "Enter text to write:")
        if text is not None:
            with open(filename, 'w') as f:
                f.write(text)
            messagebox.showinfo("Success", f"Wrote to: {filename}")

def read_file():
    filename = filedialog.askopenfilename(title="Select File to Read")
    if filename:
        if os.path.exists(filename):
            with open(filename) as f:
                content = f.read()
            messagebox.showinfo("File Contents", content)
        else:
            messagebox.showwarning("Error", "File does not exist")

def append_file():
    filename = filedialog.askopenfilename(title="Select File to Append")
    if filename:
        text = simpledialog.askstring("Append", "Enter text to append:")
        if text is not None:
            with open(filename, 'a') as f:
                f.write("\n" + text)
            messagebox.showinfo("Success", f"Appended to: {filename}")

def rename_file():
    old_name = filedialog.askopenfilename(title="Select File to Rename")
    if old_name:
        new_name = simpledialog.askstring("Rename", "Enter new name with full path:")
        if new_name:
            os.rename(old_name, new_name)
            messagebox.showinfo("Success", f"Renamed to: {new_name}")

def delete_file():
    filename = filedialog.askopenfilename(title="Select File to Delete")
    if filename:
        os.remove(filename)
        messagebox.showinfo("Deleted", f"Deleted: {filename}")

def copy_file():
    src = filedialog.askopenfilename(title="Select Source File")
    if src:
        dest = filedialog.asksaveasfilename(title="Select Destination")
        if dest:
            shutil.copy(src, dest)
            messagebox.showinfo("Copied", f"Copied to: {dest}")

def move_file():
    src = filedialog.askopenfilename(title="Select Source File")
    if src:
        dest = filedialog.asksaveasfilename(title="Select Destination")
        if dest:
            shutil.move(src, dest)
            messagebox.showinfo("Moved", f"Moved to: {dest}")

def shutdown():
    confirm = messagebox.askyesno("Shutdown", "Are you sure you want to shutdown your computer?")
    if confirm:
        os.system("shutdown /s /t 0")

# --- GUI Layout ---

root = tk.Tk()
root.title("File Operations GUI")
root.geometry("300x500")

operations = [
    ("Create File", create_file),
    ("Write File", write_file),
    ("Read File", read_file),
    ("Append File", append_file),
    ("Rename File", rename_file),
    ("Delete File", delete_file),
    ("Copy File", copy_file),
    ("Move File", move_file),
    ("Shutdown PC", shutdown),
]

for (label, func) in operations:
    tk.Button(root, text=label, command=func, width=25, pady=5).pack(pady=5)

tk.Button(root, text="Exit", command=root.quit, width=25, pady=5).pack(pady=10)

root.mainloop()
