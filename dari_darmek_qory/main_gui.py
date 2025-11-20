import json
import os
from datetime import datetime
import tkinter as tk
from tkinter import messagebox, ttk

DATA_FILE = "medicines.json"

# ======= Деректермен жұмыс =======
def load_data():
    try:
        with open(DATA_FILE, "r", encoding="utf-8") as file:
            return json.load(file)
    except FileNotFoundError:
        return []

def save_data(data):
    with open(DATA_FILE, "w", encoding="utf-8") as file:
        json.dump(data, file, indent=4, ensure_ascii=False)

# ======= Негізгі функциялар =======
def add_medicine():
    name = entry_name.get()
    qty = entry_qty.get()
    exp = entry_expiry.get()

    if not name or not qty or not exp:
        messagebox.showwarning("Қате", "Барлық өрістерді толтырыңыз!")
        return

    medicines = load_data()
    medicines.append({"name": name, "quantity": int(qty), "expiry_date": exp})
    save_data(medicines)

    entry_name.delete(0, tk.END)
    entry_qty.delete(0, tk.END)
    entry_expiry.delete(0, tk.END)
    messagebox.showinfo("Сәтті", f"{name} дәрісі қосылды!")
    show_all()

def show_all():
    for row in tree.get_children():
        tree.delete(row)
    medicines = load_data()
    for med in medicines:
        tree.insert("", tk.END, values=(med["name"], med["quantity"], med["expiry_date"]))

def search_medicine():
    search_name = entry_search.get().lower()
    for row in tree.get_children():
        tree.delete(row)
    medicines = load_data()
    found = [m for m in medicines if search_name in m["name"].lower()]
    for med in found:
        tree.insert("", tk.END, values=(med["name"], med["quantity"], med["expiry_date"]))
    if not found:
        messagebox.showinfo("Нәтиже", "Мұндай дәрі табылған жоқ.")

def delete_medicine():
    selected = tree.focus()
    if not selected:
        messagebox.showwarning("Ескерту", "Жойылатын дәріні таңдаңыз!")
        return
    values = tree.item(selected, "values")
    name = values[0]

    medicines = load_data()
    new_data = [m for m in medicines if m["name"] != name]
    save_data(new_data)
    messagebox.showinfo("Жойылды", f"{name} дәрісі өшірілді.")
    show_all()

def generate_report():
    medicines = load_data()
    today = datetime.now().date()
    total = len(medicines)
    expired = [m for m in medicines if datetime.strptime(m["expiry_date"], "%Y-%m-%d").date() < today]
    valid = total - len(expired)

    with open("report.txt", "w", encoding="utf-8") as file:
        file.write("=== Дәрі-дәрмек қоры туралы есеп ===\n")
        file.write(f"Жалпы дәрілер саны: {total}\n")
        file.write(f"Жарамды дәрілер: {valid}\n")
        file.write(f"Мерзімі өткен дәрілер: {len(expired)}\n\n")
        file.write("Мерзімі өткен дәрілер тізімі:\n")
        for med in expired:
            file.write(f"- {med['name']} ({med['expiry_date']})\n")

    messagebox.showinfo("Есеп дайын", "report.txt файлы құрылды!")

# ======= GUI бөлімі =======
root = tk.Tk()
root.title("Дәрі-дәрмек қоры жүйесі")
root.geometry("720x480")
root.config(bg="#e9f5ee")

# Жоғарғы бөлік — енгізу өрістері
frame_top = tk.Frame(root, bg="#e9f5ee")
frame_top.pack(pady=10)

tk.Label(frame_top, text="Атауы:", bg="#e9f5ee").grid(row=0, column=0)
entry_name = tk.Entry(frame_top)
entry_name.grid(row=0, column=1)

tk.Label(frame_top, text="Саны:", bg="#e9f5ee").grid(row=0, column=2)
entry_qty = tk.Entry(frame_top, width=8)
entry_qty.grid(row=0, column=3)

tk.Label(frame_top, text="Жарамдылық (YYYY-MM-DD):", bg="#e9f5ee").grid(row=0, column=4)
entry_expiry = tk.Entry(frame_top, width=12)
entry_expiry.grid(row=0, column=5)

tk.Button(frame_top, text="➕ Қосу", command=add_medicine, bg="#c1f0c1").grid(row=0, column=6, padx=5)

# Іздеу өрісі
frame_search = tk.Frame(root, bg="#e9f5ee")
frame_search.pack(pady=5)

tk.Label(frame_search, text="Іздеу:", bg="#e9f5ee").pack(side=tk.LEFT)
entry_search = tk.Entry(frame_search)
entry_search.pack(side=tk.LEFT, padx=5)
tk.Button(frame_search, text="🔍 Іздеу", command=search_medicine).pack(side=tk.LEFT)
tk.Button(frame_search, text="📋 Барлығын көрсету", command=show_all).pack(side=tk.LEFT, padx=5)

# Кесте (Treeview)
columns = ("name", "quantity", "expiry_date")
tree = ttk.Treeview(root, columns=columns, show="headings", height=10)
tree.heading("name", text="Атауы")
tree.heading("quantity", text="Саны")
tree.heading("expiry_date", text="Жарамдылық мерзімі")
tree.pack(pady=10, fill="x")

# Төменгі батырмалар
frame_bottom = tk.Frame(root, bg="#e9f5ee")
frame_bottom.pack(pady=10)

tk.Button(frame_bottom, text="🗑 Дәріні жою", command=delete_medicine, bg="#f5c2c2").pack(side=tk.LEFT, padx=10)
tk.Button(frame_bottom, text="📄 Есеп құру", command=generate_report, bg="#d6e0f5").pack(side=tk.LEFT, padx=10)
tk.Button(frame_bottom, text="❌ Шығу", command=root.destroy, bg="#f7e3a1").pack(side=tk.LEFT, padx=10)

show_all()
root.mainloop()
