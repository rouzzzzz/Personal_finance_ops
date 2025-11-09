import tkinter as tk
from tkinter import ttk, messagebox
from datetime import datetime
from finance_classes import Transaction, FinanceManager, TransactionType

class FinanceApp:
    def __init__(self, root):
        self.root = root
        self.manager = FinanceManager()
        self.root.title("Учёт личных финансов")
        self.root.geometry("800x600")
        self.create_ui()

    def create_ui(self):
        # Блок добавления операции
        frame = ttk.LabelFrame(self.root, text="Добавить операцию", padding=10)
        frame.pack(fill=tk.X, padx=10, pady=5)

        ttk.Label(frame, text="Сумма:").grid(row=0, column=0)
        self.amount_entry = ttk.Entry(frame)
        self.amount_entry.grid(row=0, column=1)

        ttk.Label(frame, text="Категория:").grid(row=1, column=0)
        self.category_var = tk.StringVar()
        self.category_box = ttk.Combobox(frame, textvariable=self.category_var)
        self.category_box["values"] = [c.name for c in self.manager.categories]
        self.category_box.grid(row=1, column=1)

        ttk.Label(frame, text="Дата (ГГГГ-ММ-ДД):").grid(row=2, column=0)
        self.date_entry = ttk.Entry(frame)
        self.date_entry.insert(0, datetime.now().strftime("%Y-%m-%d"))
        self.date_entry.grid(row=2, column=1)

        ttk.Label(frame, text="Описание:").grid(row=3, column=0)
        self.desc_entry = ttk.Entry(frame)
        self.desc_entry.grid(row=3, column=1)

        ttk.Button(frame, text="Добавить", command=self.add_transaction).grid(row=4, column=0, pady=5)
        ttk.Button(frame, text="Удалить выбранную", command=self.delete_transaction).grid(row=4, column=1)
        ttk.Button(frame, text="Аналитика", command=self.show_analytics).grid(row=4, column=2)

        # Баланс
        self.balance_label = ttk.Label(self.root, text="", font=("Arial", 12, "bold"))
        self.balance_label.pack(pady=5)
        self.update_balance()

        # Таблица
        self.tree = ttk.Treeview(self.root, columns=("Дата", "Категория", "Тип", "Сумма", "Описание"), show="headings")
        for col in self.tree["columns"]:
            self.tree.heading(col, text=col)
        self.tree.pack(fill=tk.BOTH, expand=True)
        self.update_table()

    def add_transaction(self):
        try:
            amount = float(self.amount_entry.get())
            cat_name = self.category_var.get()
            date = self.date_entry.get()
            desc = self.desc_entry.get()

            cat = next((c for c in self.manager.categories if c.name == cat_name), None)
            if not cat:
                messagebox.showwarning("Ошибка", "Выберите категорию")
                return

            self.manager.add_transaction(Transaction(amount, cat, date, desc))
            self.update_table()
            self.update_balance()
        except ValueError:
            messagebox.showerror("Ошибка", "Введите корректную сумму!")

    def delete_transaction(self):
        selected = self.tree.selection()
        if selected:
            index = self.tree.index(selected[0])
            self.manager.delete_transaction(index)
            self.update_table()
            self.update_balance()

    def update_table(self):
        for i in self.tree.get_children():
            self.tree.delete(i)
        for t in self.manager.transactions:
            self.tree.insert("", tk.END, values=(t.date, t.category.name, t.category.type.value, t.amount, t.description))

    def update_balance(self):
        balance = self.manager.get_balance()
        color = "green" if balance >= 0 else "red"
        self.balance_label.config(text=f"Баланс: {balance:.2f} руб.", foreground=color)

    def show_analytics(self):
        window = tk.Toplevel(self.root)
        window.title("Аналитика")
        for name, amount in self.manager.get_category_summary().items():
            color = "green" if amount >= 0 else "red"
            ttk.Label(window, text=f"{name}: {amount:.2f} руб.", foreground=color).pack(anchor="w", padx=10, pady=2)

if __name__ == "__main__":
    root = tk.Tk()
    app = FinanceApp(root)
    root.mainloop()