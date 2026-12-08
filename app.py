import tkinter as tk
from tkinter import messagebox
import json
import os

FILE = "contacts.json"
contacts = []

if os.path.exists(FILE):
    with open(FILE, "r") as f:
        contacts = json.load(f)

def save():
    with open(FILE, "w") as f:
        json.dump(contacts, f)

root = tk.Tk()
root.title("Contact Book")
root.geometry("400x500")

tk.Label(root, text="Name:").pack()
name_entry = tk.Entry(root, width=40)
name_entry.pack()

tk.Label(root, text="Phone:").pack()
phone_entry = tk.Entry(root, width=40)
phone_entry.pack()

listbox = tk.Listbox(root, width=50, height=10)
listbox.pack(pady=10)

def show():
    listbox.delete(0, tk.END)
    for i, c in enumerate(contacts):
        listbox.insert(tk.END, f"{i+1}. {c['name']} - {c['phone']}")
    tk.Label(root, text=f"Total: {len(contacts)}").pack()

def add():
    name = name_entry.get().strip()
    phone = phone_entry.get().strip()
    if not name or not phone:
        messagebox.showwarning("Warning", "Name aur Phone dono likho")
        return
    contacts.append({"name": name, "phone": phone})
    save()
    name_entry.delete(0, tk.END)
    phone_entry.delete(0, tk.END)
    show()

def update():
    sel = listbox.curselection()
    if not sel:
        messagebox.showwarning("Warning", "Pehle list se 1 select karo")
        return
    i = sel[0]
    name = name_entry.get().strip()
    phone = phone_entry.get().strip()
    if not name or not phone:
        messagebox.showwarning("Warning", "Upar Name aur Phone likho phir Update dabao")
        return
    contacts[i] = {"name": name, "phone": phone}
    save()
    show()

def delete():
    sel = listbox.curselection()
    if not sel:
        messagebox.showwarning("Warning", "Pehle list se 1 select karo")
        return
    del contacts[sel[0]]
    save()
    show()

tk.Button(root, text="Add Contact", command=add, width=20).pack(pady=2)
tk.Button(root, text="View Contacts", command=show, width=20).pack(pady=2)
tk.Button(root, text="Update Contact", command=update, width=20).pack(pady=2)
tk.Button(root, text="Delete Contact", command=delete, width=20).pack(pady=2)
tk.Button(root, text="Exit", command=root.destroy, width=20).pack(pady=2)

show()
root.mainloop()