import csv
from datetime import datetime
from enum import Enum

# Тип операции: доход или расход
class TransactionType(Enum):
    INCOME = "Доход"
    EXPENSE = "Расход"

# Категория (например: зарплата, еда и т.п.)
class Category:
    def __init__(self, name, type):
        self.name = name
        self.type = type

# Одна операция
class Transaction:
    def __init__(self, amount, category, date, description=""):
        self.amount = amount
        self.category = category
        self.date = date
        self.description = description

# Управление всеми операциями
class FinanceManager:
    def __init__(self, filename="transactions.csv"):
        self.filename = filename
        self.transactions = []
        self.categories = [
            Category("Зарплата", TransactionType.INCOME),
            Category("Инвестиции", TransactionType.INCOME),
            Category("Продукты", TransactionType.EXPENSE),
            Category("Транспорт", TransactionType.EXPENSE),
            Category("Развлечения", TransactionType.EXPENSE)
        ]
        self.load_from_file()

    # Добавить операцию
    def add_transaction(self, transaction):
        self.transactions.append(transaction)
        self.save_to_file()

    # Удалить операцию
    def delete_transaction(self, index):
        if 0 <= index < len(self.transactions):
            del self.transactions[index]
            self.save_to_file()

    # Баланс
    def get_balance(self):
        income = sum(t.amount for t in self.transactions if t.category.type == TransactionType.INCOME)
        expenses = sum(t.amount for t in self.transactions if t.category.type == TransactionType.EXPENSE)
        return income - expenses

    # Аналитика по категориям
    def get_category_summary(self):
        summary = {}
        for transaction in self.transactions:
            cat = transaction.category.name
            summary.setdefault(cat, 0)
            if transaction.category.type == TransactionType.INCOME:
                summary[cat] += transaction.amount
            else:
                summary[cat] -= transaction.amount
        return summary

    # Сохранить в CSV
    def save_to_file(self):
        with open(self.filename, "w", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            writer.writerow(["Amount", "Category", "Type", "Date", "Description"])
            for t in self.transactions:
                writer.writerow([t.amount, t.category.name, t.category.type.value, t.date, t.description])

    # Загрузить из CSV
    def load_from_file(self):
        try:
            with open(self.filename, "r", encoding="utf-8") as f:
                reader = csv.DictReader(f)
                for row in reader:
                    cat = next((c for c in self.categories if c.name == row["Category"]), None)
                    if cat:
                        self.transactions.append(Transaction(float(row["Amount"]), cat, row["Date"], row["Description"]))
        except FileNotFoundError:
            pass
