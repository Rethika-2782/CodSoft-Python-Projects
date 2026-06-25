import utils.session
import tkinter as tk
from tkinter import messagebox

# Create the main application window
root = tk.Tk()
root.title("To-Do List Application")
root.geometry("400x400")
root.configure(bg="#F0F0F0")  # Set a light gray background color

# --- Functions for managing tasks ---
def add_task():
    """Adds a new task from the entry field to the listbox."""
    task = entry_task.get()
    if task:
        listbox_tasks.insert(tk.END, task)
        entry_task.delete(0, tk.END)  # Clear the input field
    else:
        messagebox.showwarning("Warning", "Please enter a task.")

def delete_task():
    """Deletes the selected task from the listbox."""
    try:
        # Get the index of the selected item
        selected_task_index = listbox_tasks.curselection()[0]
        listbox_tasks.delete(selected_task_index)
    except IndexError:
        messagebox.showwarning("Warning", "Please select a task to delete.")

# --- GUI Layout ---

# Create a frame to hold the task entry and buttons
frame_input = tk.Frame(root, bg="#F0F0F0")
frame_input.pack(pady=10)

# Task entry field
entry_task = tk.Entry(
    frame_input,
    width=40,
    font=("Arial", 12),
    bd=2
)
entry_task.pack(side=tk.LEFT, padx=5)

# Add Task button
btn_add_task = tk.Button(
    frame_input,
    text="Add Task",
    command=add_task,
    bg="#4CAF50",  # Green color
    fg="white",
    font=("Arial", 10, "bold")
)
btn_add_task.pack(side=tk.LEFT, padx=5)

# Create a frame to hold the listbox and scrollbar
frame_tasks = tk.Frame(root)
frame_tasks.pack(pady=10, padx=10, fill=tk.BOTH, expand=True)

# Create the listbox to display tasks
listbox_tasks = tk.Listbox(
    frame_tasks,
    height=15,
    width=50,
    font=("Arial", 12),
    selectmode=tk.SINGLE,
    bg="white",
    bd=1,
    highlightthickness=0
)
listbox_tasks.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)

# Add a scrollbar to the listbox for better navigation
scrollbar_tasks = tk.Scrollbar(frame_tasks)
scrollbar_tasks.pack(side=tk.RIGHT, fill=tk.Y)
listbox_tasks.config(yscrollcommand=scrollbar_tasks.set)
scrollbar_tasks.config(command=listbox_tasks.yview)

# Delete Task button
btn_delete_task = tk.Button(
    root,
    text="Delete Selected Task",
    command=delete_task,
    bg="#F44336",  # Red color
    fg="white",
    font=("Arial", 10, "bold")
)
btn_delete_task.pack(pady=10)

# Start the main event loop
root.mainloop()
