import tkinter as tk
from tkinter import ttk, messagebox, simpledialog, filedialog
from medicine import Medicine
from data_handler import load_data, save_data
from datetime import datetime
import logging
import requests
import csv
import json

# ===== Logging Setup =====
logging.basicConfig(filename="app.log", level=logging.INFO,
                    format="%(asctime)s — %(levelname)s — %(message)s")

# ===== GUI Setup =====
root = tk.Tk()
root.title("💊 Дәрі-дәрмек қоры")
root.geometry("850x550")
root.config(bg="#e9f5ee")

# Treeview Columns (Категория қосылған)
columns = ("name", "category", "quantity", "expiry")
tree = ttk.Treeview(root, columns=columns, show="headings")
tree.heading("name", text="Атауы")
tree.heading("category", text="Категория")
tree.heading("quantity", text="Саны")
tree.heading("expiry", text="Жарамдылық мерзімі")
tree.pack(pady=10, fill="x")


# ===== API Function =====
def get_drug_info(drug_name):
    if not drug_name:
        return "Дәрінің ағылшынша атауы (en_name) көрсетілмеген."

    # FDA API (бренд атауы бойынша іздеу)
    url = f"https://api.fda.gov/drug/label.json?search=openfda.brand_name:{drug_name}&limit=1"
    logging.info(f"API сұрауы жіберілді: {url}")

    try:
        resp = requests.get(url, timeout=10)

        if resp.status_code != 200:
            logging.error(f"API HTTP қатесі: {resp.status_code}")
            return f"API қателігі: HTTP {resp.status_code}. Сервер қатесі."

        data = resp.json()
        results = data.get("results", [])

        if results:
            return results[0].get("purpose", ["Ақпарат жоқ"])[0]
        else:
            return "FDA дерекқорынан ақпарат табылмады."

    except requests.exceptions.Timeout:
        logging.error("API уақыты бітті.")
        return "API қателігі: Уақыт бітті (Timeout). Желі баяу болуы мүмкін."
    except requests.exceptions.RequestException as e:
        logging.error(f"API желілік қатесі: {e}")
        return f"API қателігі: Желілік қосылым қатесі ({e.__class__.__name__})."
    except Exception as e:
        logging.error(f"Белгісіз қате: {e}")
        return "API қателігі: Белгісіз ішкі қате."


def get_api_info():
    selected = tree.selection()
    if not selected:
        messagebox.showwarning("Ескерту", "Алдымен дәріні таңдаңыз!")
        return

    item = tree.item(selected[0])
    name = item["values"][0]
    data = load_data()

    en_name = ""
    local_description = "Жергілікті сипаттама жоқ."

    for med in data:
        if med["name"] == name:
            en_name = med.get("en_name", "")
            local_description = med.get("description", local_description)
            break

    api_info = get_drug_info(en_name)

    final_info = f"Атауы: **{name}** (Ағылшынша: {en_name or 'көрсетілмеген'})\n\n"

    # Қателерді және табылмаған ақпаратты өңдеу
    if api_info.startswith("API қателігі") or api_info.startswith("Дәрінің ағылшынша") or api_info.startswith(
            "FDA дерекқорынан"):
        final_info += f"⚠️ **API мәселесі:** {api_info}\n\n"
        final_info += f"📖 **Жергілікті сипаттама:**\n{local_description}"
    else:
        final_info += f"🌐 **API (FDA) ақпараты:**\n{api_info}"

    messagebox.showinfo(f"{name} туралы ақпарат", final_info)


# ===== Utility Functions =====

def refresh_table():
    for row in tree.get_children():
        tree.delete(row)
    medicines = load_data()
    today = datetime.now()

    for med in medicines:
        expiry = datetime.strptime(med["expiry_date"], "%Y-%m-%d")
        days_left = (expiry - today).days
        color = "black"
        if days_left < 0:
            color = "red"
        elif days_left <= 30:
            color = "orange"

        category = med.get("category", "Белгісіз")

        tree.insert("", "end",
                    values=(med["name"], category, med["quantity"], med["expiry_date"]),
                    tags=(color,))
    tree.tag_configure("red", foreground="red")
    tree.tag_configure("orange", foreground="orange")
    tree.tag_configure("black", foreground="black")


def add_medicine():
    try:
        name = simpledialog.askstring("Қосу", "Дәрі атауы:")
        if not name: return
        en_name = simpledialog.askstring("Қосу", "Ағылшынша атауы:")
        quantity = int(simpledialog.askstring("Қосу", "Саны:"))
        expiry = simpledialog.askstring("Қосу", "Жарамдылық (YYYY-MM-DD):")
        description = simpledialog.askstring("Қосу", "Сипаттама:", initialvalue="")
        category = simpledialog.askstring("Қосу", "Категория:", initialvalue="Басқа")

        datetime.strptime(expiry, "%Y-%m-%d")

        med = Medicine(name, en_name, quantity, expiry, description, category)
        data = load_data()
        data.append(med.to_dict())
        save_data(data)
        logging.info(f"{name} дәрісі қосылды")
        refresh_table()
        messagebox.showinfo("Сәтті", f"{name} дәрісі қосылды!")
    except ValueError:
        messagebox.showerror("Қате", "Сан немесе дата форматы дұрыс емес!")
    except Exception as e:
        messagebox.showerror("Қате", f"Қате: {e}")


def edit_medicine():
    selected = tree.selection()
    if not selected:
        messagebox.showwarning("Ескерту", "Алдымен дәріні таңдаңыз!")
        return

    item = tree.item(selected[0])
    old_name = item["values"][0]
    data = load_data()

    for med in data:
        if med["name"] == old_name:
            try:
                current_en = med.get("en_name", "")
                current_desc = med.get("description", "")
                current_cat = med.get("category", "Басқа")

                new_name = simpledialog.askstring("Өңдеу", "Жаңа атау:", initialvalue=med["name"])
                new_en = simpledialog.askstring("Өңдеу", "Жаңа ағылшынша атау:", initialvalue=current_en)
                new_qty = int(simpledialog.askstring("Өңдеу", "Жаңа сан:", initialvalue=str(med["quantity"])))
                new_exp = simpledialog.askstring("Өңдеу", "Жаңа жарамдылық (YYYY-MM-DD):",
                                                 initialvalue=med["expiry_date"])
                new_desc = simpledialog.askstring("Өңдеу", "Жаңа сипаттама:", initialvalue=current_desc)
                new_cat = simpledialog.askstring("Өңдеу", "Жаңа категория:", initialvalue=current_cat)

                datetime.strptime(new_exp, "%Y-%m-%d")

                med["name"] = new_name
                med["en_name"] = new_en
                med["quantity"] = new_qty
                med["expiry_date"] = new_exp
                med["description"] = new_desc
                med["category"] = new_cat

                save_data(data)
                logging.info(f"{old_name} → {new_name} өзгертілді")
                refresh_table()
                messagebox.showinfo("Өзгертілді", f"{old_name} өзгертілді!")
            except ValueError:
                messagebox.showerror("Қате", "Сан немесе дата форматы дұрыс емес!")
            except Exception as e:
                messagebox.showerror("Қате", f"Қате: {e}")
            break


def delete_medicine():
    selected = tree.selection()
    if not selected:
        messagebox.showwarning("Ескерту", "Алдымен дәріні таңдаңыз!")
        return
    name = tree.item(selected[0])["values"][0]
    data = load_data()
    new_data = [m for m in data if m["name"] != name]
    save_data(new_data)
    logging.info(f"{name} дәрісі жойылды")
    refresh_table()
    messagebox.showinfo("Жойылды", f"{name} дәрісі жойылды!")


def search_medicine():
    query = simpledialog.askstring("Іздеу", "Дәрі атауы немесе категория:")
    if not query: return

    # Кестені тазалау
    for row in tree.get_children():
        tree.delete(row)

    data = load_data()
    query_lower = query.lower()

    # Атау немесе Категория бойынша іздеу
    filtered = [m for m in data if query_lower in m["name"].lower() or query_lower in m.get("category", "").lower()]

    for med in filtered:
        tree.insert("", "end", values=(med["name"], med.get("category", ""), med["quantity"], med["expiry_date"]))


def show_expired():
    for row in tree.get_children(): tree.delete(row)
    data = load_data()
    today = datetime.now()
    expired = [m for m in data if datetime.strptime(m["expiry_date"], "%Y-%m-%d") < today]

    if not expired:
        messagebox.showinfo("Сүзу", "Мерзімі өткен дәрілер табылмады.")
        return

    for med in expired:
        tree.insert("", "end",
                    values=(med["name"], med.get("category", ""), med["quantity"], med["expiry_date"]),
                    tags=("red",))


def show_soon_expire():
    for row in tree.get_children(): tree.delete(row)
    data = load_data()
    today = datetime.now()
    soon = [m for m in data if 0 <= (datetime.strptime(m["expiry_date"], "%Y-%m-%d") - today).days <= 30]

    if not soon:
        messagebox.showinfo("Сүзу", "Жақында мерзімі бітетін дәрілер табылмады.")
        return

    for med in soon:
        tree.insert("", "end",
                    values=(med["name"], med.get("category", ""), med["quantity"], med["expiry_date"]),
                    tags=("orange",))


def filter_by_category():
    query_category = simpledialog.askstring("Категория бойынша сүзу", "Категория атауын енгізіңіз:")
    if not query_category: return

    for row in tree.get_children(): tree.delete(row)

    data = load_data()
    query_lower = query_category.lower()

    filtered = [m for m in data if query_lower in m.get("category", "").lower()]

    if not filtered:
        messagebox.showinfo("Сүзу", f"'{query_category}' категориясы бойынша дәрілер табылмады.")
        return

    for med in filtered:
        today = datetime.now()
        expiry = datetime.strptime(med["expiry_date"], "%Y-%m-%d")
        days_left = (expiry - today).days
        color = "black"
        if days_left < 0:
            color = "red"
        elif days_left <= 30:
            color = "orange"

        tree.insert("", "end",
                    values=(med["name"], med.get("category", ""), med["quantity"], med["expiry_date"]),
                    tags=(color,))

    messagebox.showinfo("Сүзу", f"'{query_category}' категориясы бойынша {len(filtered)} дәрі табылды.")


def export_csv():
    data = load_data()
    if not data:
        messagebox.showwarning("Ескерту", "Экспорттау үшін деректер жоқ!")
        return

    filename = filedialog.asksaveasfilename(
        defaultextension=".csv",
        filetypes=[("CSV files", "*.csv"), ("All files", "*.*")],
        initialfile="medicine_report.csv"
    )

    if not filename: return

    try:
        fieldnames = ["name", "en_name", "category", "quantity", "expiry_date", "description"]

        with open(filename, 'w', newline='', encoding='utf-8') as csvfile:
            writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
            writer.writeheader()
            for med in data:
                row = {key: med.get(key, '') for key in fieldnames}
                writer.writerow(row)

        messagebox.showinfo("Экспорт", f"Деректер CSV файлына сәтті экспортталды:\n{filename}")
    except Exception as e:
        messagebox.showerror("Қате", f"CSV экспорттау қатесі: {e}")
        logging.error(f"CSV экспорттау қатесі: {e}")


def generate_report():
    data = load_data()
    with open("report.txt", "w", encoding="utf-8") as f:
        f.write("=== Дәрі-дәрмек есебі ===\n\n")
        f.write(f"{'Атауы':<20} {'Категория':<15} {'Саны':<10} {'Жарамдылық':<15}\n")
        f.write("-" * 60 + "\n")
        for m in data:
            f.write(f"{m['name']:<20} {m.get('category', '-'):<15} {m['quantity']:<10} {m['expiry_date']:<15}\n")
    messagebox.showinfo("Есеп", "report.txt файлы құрылды!")


# ===== Buttons Frame =====

# 👇 NameError қатесін болдырмау үшін Frame-ді осы жерде анықтаймыз
frame = tk.Frame(root, bg="#e9f5ee")
frame.pack(pady=10)

# 1-қатар (Басқару)
tk.Button(frame, text="➕ Қосу", command=add_medicine, width=12, bg="#c1f0c1").grid(row=0, column=0, padx=5, pady=5)
tk.Button(frame, text="✏️ Өңдеу", command=edit_medicine, width=12, bg="#f7f3b2").grid(row=0, column=1, padx=5, pady=5)
tk.Button(frame, text="❌ Жою", command=delete_medicine, width=12, bg="#f5c2c2").grid(row=0, column=2, padx=5, pady=5)
tk.Button(frame, text="🔍 Іздеу", command=search_medicine, width=12, bg="#d6e0f5").grid(row=0, column=3, padx=5, pady=5)
# API түймесін 1-қатарға орналастыру үшін орынды өзгерттік
tk.Button(frame, text="ℹ️ Ақпарат", command=get_api_info, width=12, bg="#a1f3c4").grid(row=0, column=4, padx=5, pady=5)

# 2-қатар (Сүзу және Экспорт)
tk.Button(frame, text="🕒 Мерзімі өткен", command=show_expired, width=14, bg="#f4a1a1").grid(row=1, column=0, padx=5,
                                                                                            pady=5)
tk.Button(frame, text="⏳ Жақында бітетін", command=show_soon_expire, width=14, bg="#f3e3a1").grid(row=1, column=1,
                                                                                                  padx=5, pady=5)
tk.Button(frame, text="🗂️ Категория", command=filter_by_category, width=14, bg="#f3c4a1").grid(row=1, column=2, padx=5,
                                                                                               pady=5)
tk.Button(frame, text="💾 CSV Экспорт", command=export_csv, width=14, bg="#87c7b4").grid(row=1, column=3, padx=5, pady=5)
tk.Button(frame, text="📄 Есеп (TXT)", command=generate_report, width=14, bg="#82b3c9").grid(row=1, column=4, padx=5,
                                                                                            pady=5)

# 3-қатар (Барлығын көрсету)
tk.Button(frame, text="🔄 Барлығын көрсету", command=refresh_table, width=16, bg="#c4d6f7").grid(row=2, column=0,
                                                                                                columnspan=5, padx=5,
                                                                                                pady=5)

refresh_table()
root.mainloop()