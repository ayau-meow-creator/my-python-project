# medicine.py (Өзгертулер)
from datetime import datetime

class Medicine:
    # 'category' параметрін қостық
    def __init__(self, name, en_name, quantity, expiry_date, description="", category="Басқа"):
        self.name = name
        self.en_name = en_name
        self.quantity = quantity
        self.expiry_date = datetime.strptime(expiry_date, "%Y-%m-%d")
        self.description = description
        self.category = category # Жаңа өріс

    def is_expired(self):
        return self.expiry_date < datetime.now()

    def days_left(self):
        return (self.expiry_date - datetime.now()).days

    def to_dict(self):
        return {
            "name": self.name,
            "en_name": self.en_name,
            "quantity": self.quantity,
            "expiry_date": self.expiry_date.strftime("%Y-%m-%d"),
            "description": self.description,
            "category": self.category # Сөздікке қосу
        }