class Database:
    def __init__(self):
        self.data = {}


class Transaction:
    def __init__(self, db):
        self.db = db
        self.snapshot = None

    def __enter__(self):
        self.snapshot = self.db.data.copy()
        return self.db

    def __exit__(self, exc_type, exc_value, traceback):
        if exc_type is not None:
            self.db.data.clear()
            self.db.data.update(self.snapshot)

        return False


db = Database()

db.data = {
    "name": "Максим",
    "balance": 1000
}

print("До транзакції:", db.data)

try:
    with Transaction(db) as transaction:
        transaction.data["balance"] = 5000
        transaction.data["city"] = "Київ"

        raise ValueError("Помилка транзакції")

except ValueError as error:
    print("Виникла помилка:", error)

print("Після транзакції:", db.data)
