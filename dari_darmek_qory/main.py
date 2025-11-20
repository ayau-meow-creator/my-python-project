import json
import os
from datetime import datetime
import tkinter as tk
from tkinter import ttk, messagebox, simpledialog

DATA_FILE = "medicines.json"


# ======= ДЕРЕКТЕР =======
def load_data():
    if not os.path.exists(DATA_FILE):
        return []
    with open(DATA_FILE, "r", encoding="utf-8") as f:
        return json.load(f)


def save_data(data):
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=4, ensure_ascii=False)


# ======= НЕГІЗГІ ФУНКЦИЯЛАР =======
def refresh_table():
    for i in tree.get_children():
        tree.delete(i)

    data = load_data()
    today = datetime.now()

    for med in data:
        expiry = datetime.strptime(med["expiry_date"], "%Y-%m-%d")
        days_left = (expiry - today).days
        color = "black"
        if days_left < 0:
            color = "red"
        elif days_left <= 30:
            color = "orange"

        tree.insert("", "end", values=(med["name"], med["quantity"], med["expiry_date"]), tags=(color,))

    tree.tag_configure("red", foreground="red")
    tree.tag_configure("orange", foreground="orange")
    tree.tag_configure("black", foreground="black")


def add_medicine():
    name = simpledialog.askstring("Қосу", "Дәрі атауы:")
    if not name:
        return
    try:
        quantity = int(simpledialog.askstring("Қосу", "Саны:"))
    except:
        messagebox.showerror("Қате", "Сан дұрыс енгізілмеді!")
        return
    expiry = simpledialog.askstring("Қосу", "Жарамдылық мерзімі (YYYY-MM-DD):")
    try:
        datetime.strptime(expiry, "%Y-%m-%d")
    except:
        messagebox.showerror("Қате", "Мерзім форматы дұрыс емес!")
        return

    data = load_data()
    data.append({"name": name, "quantity": quantity, "expiry_date": expiry})
    save_data(data)
    refresh_table()
    messagebox.showinfo("Сәтті", f"{name} дәрісі қосылды!")


def delete_medicine():
    selected = tree.selection()
    if not selected:
        messagebox.showwarning("Назар аудар", "Алдымен жойылатын дәріні таңда!")
        return
    item = tree.item(selected[0])
    name = item["values"][0]

    data = load_data()
    new_data = [m for m in data if m["name"] != name]
    save_data(new_data)
    refresh_table()
    messagebox.showinfo("Жойылды", f"{name} дәрісі жойылды!")


def search_medicine():
    query = search_entry.get().lower()
    for i in tree.get_children():
        tree.delete(i)

    data = load_data()
    filtered = [m for m in data if query in m["name"].lower()]

    for med in filtered:
        tree.insert("", "end", values=(med["name"], med["quantity"], med["expiry_date"]))


def generate_report():
    data = load_data()
    with open("esep.txt", "w", encoding="utf-8") as f:
        f.write("💊 Дәрі-дәрмек қоры туралы есеп\n\n")
        for m in data:
            f.write(f"{m['name']} — {m['quantity']} дана — жарамды дейін: {m['expiry_date']}\n")
    messagebox.showinfo("Есеп", "Есеп 'esep.txt' файлына сақталды!")


# ======= ГРАФИКАЛЫҚ ИНТЕРФЕЙС =======
root = tk.Tk()
root.title("💊 Дәрі-дәрмек қоры мен жарамдылық мерзімі")
root.geometry("650x450")
root.configure(bg="#f5f6fa")

title_label = tk.Label(root, text="💊 Дәрі-дәрмек қоры", font=("Arial", 18, "bold"), bg="#f5f6fa")
title_label.pack(pady=10)

frame = tk.Frame(root)
frame.pack(fill="both", expand=True, padx=10, pady=5)

tree = ttk.Treeview(frame, columns=("name", "quantity", "expiry"), show="headings")
tree.heading("name", text="Дәрі атауы")
tree.heading("quantity", text="Саны")
tree.heading("expiry", text="Жарамдылық мерзімі")
tree.pack(fill="both", expand=True)

# ======= БАТЫРМАЛАР =======
btn_frame = tk.Frame(root, bg="#f5f6fa")
btn_frame.pack(pady=10)

tk.Button(btn_frame, text="➕ Қосу", bg="#a3de83", command=add_medicine, width=12).grid(row=0, column=0, padx=5)
tk.Button(btn_frame, text="❌ Жою", bg="#e26d5c", command=delete_medicine, width=12).grid(row=0, column=1, padx=5)
tk.Button(btn_frame, text="📄 Есеп шығару", bg="#82b3c9", command=generate_report, width=15).grid(row=0, column=2, padx=5)

search_entry = tk.Entry(btn_frame, width=20)
search_entry.grid(row=0, column=3, padx=5)
tk.Button(btn_frame, text="🔍 Іздеу", command=search_medicine, width=10).grid(row=0, column=4, padx=5)

refresh_table()

root.mainloop()

