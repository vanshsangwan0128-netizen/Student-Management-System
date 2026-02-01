import tkinter as tk
from tkinter import messagebox
import sqlite3

# ---------------- DATABASE ----------------
conn = sqlite3.connect("students.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS students (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    roll TEXT NOT NULL UNIQUE,
    course TEXT NOT NULL
)
""")
conn.commit()

# ---------------- FUNCTIONS ----------------
def add_student():
    name = name_entry.get()
    roll = roll_entry.get()
    course = course_entry.get()

    if name == "" or roll == "" or course == "":
        messagebox.showerror("Error", "All fields are required!")
        return

    try:
        cursor.execute("INSERT INTO students (name, roll, course) VALUES (?, ?, ?)",
                       (name, roll, course))
        conn.commit()
        messagebox.showinfo("Success", "Student Added Successfully")
        clear_fields()
        show_students()
    except:
        messagebox.showerror("Error", "Roll number already exists!")

def show_students():
    listbox.delete(0, tk.END)
    cursor.execute("SELECT * FROM students")
    for row in cursor.fetchall():
        listbox.insert(tk.END, row)

def delete_student():
    selected = listbox.get(tk.ACTIVE)
    if not selected:
        messagebox.showerror("Error", "Select a student first")
        return

    cursor.execute("DELETE FROM students WHERE id=?", (selected[0],))
    conn.commit()
    messagebox.showinfo("Success", "Student Deleted")
    show_students()

def search_student():
    roll = roll_entry.get()
    cursor.execute("SELECT * FROM students WHERE roll=?", (roll,))
    result = cursor.fetchone()

    listbox.delete(0, tk.END)
    if result:
        listbox.insert(tk.END, result)
    else:
        messagebox.showinfo("Not Found", "Student not found")

def update_student():
    selected = listbox.get(tk.ACTIVE)
    if not selected:
        messagebox.showerror("Error", "Select a student first")
        return

    name = name_entry.get()
    roll = roll_entry.get()
    course = course_entry.get()

    cursor.execute("""
    UPDATE students
    SET name=?, roll=?, course=?
    WHERE id=?
    """, (name, roll, course, selected[0]))

    conn.commit()
    messagebox.showinfo("Success", "Student Updated")
    show_students()

def clear_fields():
    name_entry.delete(0, tk.END)
    roll_entry.delete(0, tk.END)
    course_entry.delete(0, tk.END)

# ---------------- GUI ----------------
root = tk.Tk()
root.title("Student Management System")
root.geometry("500x500")

title = tk.Label(root, text="Student Management System", font=("Arial", 16, "bold"))
title.pack(pady=10)

# Form Frame
form = tk.Frame(root)
form.pack(pady=10)

tk.Label(form, text="Name").grid(row=0, column=0, padx=5, pady=5)
name_entry = tk.Entry(form)
name_entry.grid(row=0, column=1)

tk.Label(form, text="Roll No").grid(row=1, column=0, padx=5, pady=5)
roll_entry = tk.Entry(form)
roll_entry.grid(row=1, column=1)

tk.Label(form, text="Course").grid(row=2, column=0, padx=5, pady=5)
course_entry = tk.Entry(form)
course_entry.grid(row=2, column=1)

# Buttons
btn_frame = tk.Frame(root)
btn_frame.pack(pady=10)

tk.Button(btn_frame, text="Add", width=10, command=add_student).grid(row=0, column=0, padx=5)
tk.Button(btn_frame, text="Update", width=10, command=update_student).grid(row=0, column=1, padx=5)
tk.Button(btn_frame, text="Delete", width=10, command=delete_student).grid(row=0, column=2, padx=5)
tk.Button(btn_frame, text="Search", width=10, command=search_student).grid(row=0, column=3, padx=5)

# Listbox
listbox = tk.Listbox(root, width=60)
listbox.pack(pady=10)

show_students()

root.mainloop()
