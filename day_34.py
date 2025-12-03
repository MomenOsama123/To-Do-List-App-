import tkinter as tk
from tkinter import messagebox

root=tk.Tk()
root.title("To do List App")
root.geometry("400x400")
#root.set.resizable(False, False)
root.configure(bg="#55043e")

def add_task():
    task = entry_field.get()
    if task.strip():
        task_listbox.insert(tk.END, task)
        entry_field.delete(0, tk.END)
    else:
        messagebox.showwarning("Input Error", "Please enter a task.")

def delete_task():
    selected=task_listbox.curselection()
    if selected:
        task_listbox.delete(selected[0])
    else:
        messagebox.showwarning("Selection Error", "Please select a task to delete.")
    
def clear_tasks():
    task_listbox.delete(0, tk.END)    
    
    
title_lable =tk.Label(root, text="To Do List", bg="#55043e", fg="white", font=("Helvetica", 24))
title_lable.pack(pady=10)    
    
    
entry_field=tk.Entry(root,font=("Helvetica", 14),width=30)
entry_field.pack(pady=10) 

button_frame=tk.Frame(root, bg="#55043e")
button_frame.pack(pady=10)


add_button=tk.Button(button_frame,text="Add Task", command=add_task, bg="#28a745", fg="white", font=("Helvetica", 12))
add_button.grid(row=0, column=0, padx=5)

delete_button=tk.Button(button_frame, text="Delete Task", command=delete_task, bg="#dc3545", fg="white", font=("Helvetica", 12))    
delete_button.grid(row=0, column=1, padx=5)

clear_button=tk.Button(button_frame, text="Clear All", command=clear_tasks, bg="#ffc107", fg="white", font=("Helvetica", 12))    
clear_button.grid(row=0, column=2, padx=5)

frame=tk.Frame(root)
frame.pack(pady=10)

scrollbar=tk.Scrollbar(frame)
scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

task_listbox=tk.Listbox(frame, width=50, height=10, yscrollcommand=scrollbar.set, font=("Helvetica", 12))
task_listbox.pack(pady=10)
scrollbar.config(command=task_listbox.yview)

exit_button=tk.Button(root, text="Exit", command=root.quit, bg="#6c757d", fg="white", font=("Helvetica", 12))
exit_button.pack(pady=10)

root.mainloop()
