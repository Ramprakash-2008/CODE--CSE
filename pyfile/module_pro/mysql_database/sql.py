import sqlite3
import os
import shutil
from tkinter import *
from tkinter import messagebox

win = Tk()
win.title("SQLite Full DB Manager")
win.geometry("650x600")

# Variables
db_name = StringVar()
table_name = StringVar()
col1 = StringVar()
col2 = StringVar()
col3 = StringVar()
row1 = StringVar()
row2 = StringVar()
row3 = StringVar()
output_text = StringVar()

# Helpers
def get_db_path():
    name = db_name.get().strip()
    if not name:
        messagebox.showerror("Error", "Enter a database name.")
        return None
    if not name.endswith(".db"):
        name += ".db"
    return os.path.abspath(name)

# Database actions
def create_db():
    path = get_db_path()
    if path:
        if os.path.exists(path):
            messagebox.showwarning("Exists", "Database already exists.")
        else:
            open(path, 'w').close()
            messagebox.showinfo("Created", f"Database created:\n{path}")
            output_text.set(f"Created database: {path}")

def open_db():
    path = get_db_path()
    if not path:
        return
    if os.path.exists(path):
        try:
            conn = sqlite3.connect(path)
            conn.execute("SELECT name FROM sqlite_master WHERE type='table'")
            conn.close()
            messagebox.showinfo("Opened", f"Database is valid and opened:\n{path}")
            output_text.set(f"Opened database: {path}")
        except Exception as e:
            messagebox.showerror("Error", f"Failed to open DB:\n{e}")
    else:
        messagebox.showerror("Not Found", f"File does not exist:\n{path}")

def delete_db():
    path = get_db_path()
    if path and os.path.exists(path):
        if messagebox.askyesno("Confirm Delete", f"Delete database?\n{path}"):
            os.remove(path)
            db_name.set("")
            output_text.set("Database deleted.")
    else:
        messagebox.showerror("Error", "Database does not exist.")

def rename_db():
    old_path = get_db_path()
    if not old_path or not os.path.exists(old_path):
        messagebox.showerror("Error", "Original DB not found.")
        return

    def do_rename():
        new_name = rename_var.get().strip()
        if not new_name.endswith(".db"):
            new_name += ".db"
        new_path = os.path.abspath(new_name)
        if os.path.exists(new_path):
            messagebox.showerror("Error", "New name already exists.")
        else:
            shutil.move(old_path, new_path)
            db_name.set(new_name)
            rename_win.destroy()
            messagebox.showinfo("Renamed", f"Renamed to:\n{new_name}")
            output_text.set(f"Renamed to {new_name}")

    rename_win = Toplevel(win)
    rename_win.title("Rename DB")
    rename_win.geometry("300x100")
    rename_var = StringVar()

    Label(rename_win, text="New DB Name:").pack(pady=5)
    Entry(rename_win, textvariable=rename_var).pack()
    Button(rename_win, text="Rename", command=do_rename).pack(pady=5)

# Table and row actions
def create_table():
    path = get_db_path()
    if not path or not os.path.exists(path):
        messagebox.showerror("Error", "Database does not exist.")
        return
    tname, c1, c2, c3 = table_name.get().strip(), col1.get().strip(), col2.get().strip(), col3.get().strip()
    if not all([tname, c1, c2, c3]):
        messagebox.showerror("Error", "Fill all table and column names.")
        return
    conn = sqlite3.connect(path)
    cur = conn.cursor()
    try:
        cur.execute(f"CREATE TABLE IF NOT EXISTS {tname} ({c1} TEXT, {c2} TEXT, {c3} TEXT)")
        conn.commit()
        messagebox.showinfo("Success", f"Table `{tname}` created.")
        output_text.set(f"Table `{tname}` created in {os.path.basename(path)}")
    except Exception as e:
        messagebox.showerror("Error", str(e))
    conn.close()

def insert_row():
    path = get_db_path()
    tname = table_name.get().strip()
    conn = sqlite3.connect(path)
    cur = conn.cursor()
    try:
        cur.execute(f"INSERT INTO {tname} VALUES (?, ?, ?)", (row1.get(), row2.get(), row3.get()))
        conn.commit()
        messagebox.showinfo("Success", "Row inserted.")
        output_text.set(f"Inserted row into {tname}")
    except Exception as e:
        messagebox.showerror("Insert Error", str(e))
    conn.close()

def view_table():
    path = get_db_path()
    tname = table_name.get().strip()
    conn = sqlite3.connect(path)
    cur = conn.cursor()
    try:
        cur.execute(f"SELECT * FROM {tname}")
        rows = cur.fetchall()
        output_text.set("\n".join(str(r) for r in rows) or "Table is empty.")
    except Exception as e:
        output_text.set("Error: " + str(e))
    conn.close()

# --- GUI Layout ---

Label(win, text="Enter Database Name (.db):", font=('Arial', 10, 'bold')).pack(pady=5)
Entry(win, textvariable=db_name, width=40).pack()

Button(win, text="Create DB", width=20, command=create_db).pack(pady=2)
Button(win, text="Open DB", width=20, command=open_db).pack(pady=2)
Button(win, text="Delete DB", width=20, command=delete_db).pack(pady=2)
Button(win, text="Rename DB", width=20, command=rename_db).pack(pady=2)

Label(win, text="Table Name:", font=('Arial', 10, 'bold')).pack(pady=5)
Entry(win, textvariable=table_name, width=30).pack()

Label(win, text="Column Names (3):").pack()
Entry(win, textvariable=col1).pack()
Entry(win, textvariable=col2).pack()
Entry(win, textvariable=col3).pack()
Button(win, text="Create Table", width=20, command=create_table).pack(pady=5)

Label(win, text="Insert Row Values:").pack()
Entry(win, textvariable=row1).pack()
Entry(win, textvariable=row2).pack()
Entry(win, textvariable=row3).pack()
Button(win, text="Insert Row", width=20, command=insert_row).pack(pady=5)

Button(win, text="View All Rows", width=20, command=view_table).pack(pady=5)

Label(win, text="Output:").pack()
Label(win, textvariable=output_text, width=80, height=10, bg="white", relief="sunken", anchor="nw", justify=LEFT).pack(padx=10, pady=5)

win.mainloop()
