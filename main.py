import tkinter as tk
from tkinter import messagebox
import json
import os

# -----------------------------
# File to store tasks
# -----------------------------
FILE_NAME = "tasks.json"


# -----------------------------
# Load tasks from JSON file
# -----------------------------
def load_tasks():
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, "r") as file:
            try:
                return json.load(file)
            except:
                return []
    return []


# -----------------------------
# Save tasks to JSON file
# -----------------------------
def save_tasks():
    with open(FILE_NAME, "w") as file:
        json.dump(tasks, file, indent=4)


# -----------------------------
# Add Task
# -----------------------------
def add_task():
    task = task_entry.get()

    if task.strip() == "":
        messagebox.showwarning("Warning", "Task cannot be empty!")
        return

    tasks.append({
        "task": task,
        "done": False
    })

    save_tasks()
    task_entry.delete(0, tk.END)
    display_tasks()


# -----------------------------
# Display Tasks
# -----------------------------
def display_tasks():
    listbox.delete(0, tk.END)

    for task in tasks:
        status = "✅" if task["done"] else "❌"
        listbox.insert(
            tk.END,
            f"{status} {task['task']}"
        )


# -----------------------------
# Mark Task Completed
# -----------------------------
def complete_task():
    try:
        selected_task = listbox.curselection()[0]
        tasks[selected_task]["done"] = True

        save_tasks()
        display_tasks()

    except:
        messagebox.showwarning(
            "Warning",
            "Please select a task!"
        )


# -----------------------------
# Delete Task
# -----------------------------
def delete_task():
    try:
        selected_task = listbox.curselection()[0]

        tasks.pop(selected_task)

        save_tasks()
        display_tasks()

    except:
        messagebox.showwarning(
            "Warning",
            "Please select a task!"
        )


# -----------------------------
# Main Window
# -----------------------------
root = tk.Tk()

root.title("To-Do List App")
root.geometry("500x600")
root.config(bg="#f5f5f5")


# -----------------------------
# Title
# -----------------------------
title = tk.Label(
    root,
    text="📝 My To-Do List",
    font=("Arial", 22, "bold"),
    bg="#f5f5f5",
    fg="#333"
)

title.pack(pady=20)


# -----------------------------
# Task Entry
# -----------------------------
task_entry = tk.Entry(
    root,
    font=("Arial", 14),
    width=30,
    bd=3
)

task_entry.pack(pady=10)


# -----------------------------
# Add Button
# -----------------------------
add_button = tk.Button(
    root,
    text="Add Task",
    font=("Arial", 12, "bold"),
    bg="#4CAF50",
    fg="white",
    width=20,
    command=add_task
)

add_button.pack(pady=10)


# -----------------------------
# Task List
# -----------------------------
listbox = tk.Listbox(
    root,
    font=("Arial", 13),
    width=45,
    height=15,
    bd=3,
    selectbackground="#a6a6a6"
)

listbox.pack(pady=20)


# -----------------------------
# Complete Button
# -----------------------------
complete_button = tk.Button(
    root,
    text="Mark Completed",
    font=("Arial", 12, "bold"),
    bg="#2196F3",
    fg="white",
    width=20,
    command=complete_task
)

complete_button.pack(pady=5)


# -----------------------------
# Delete Button
# -----------------------------
delete_button = tk.Button(
    root,
    text="Delete Task",
    font=("Arial", 12, "bold"),
    bg="#f44336",
    fg="white",
    width=20,
    command=delete_task
)

delete_button.pack(pady=10)


# -----------------------------
# Load Existing Tasks
# -----------------------------
tasks = load_tasks()

display_tasks()


# -----------------------------
# Run Application
# -----------------------------
root.mainloop()