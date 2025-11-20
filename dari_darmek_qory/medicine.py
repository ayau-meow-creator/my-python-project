from datetime import datetime

class Medicine:
    def __init__(self, name, quantity, expiry_date):
        self.name = name
        self.quantity = quantity
        self.expiry_date = datetime.strptime(expiry_date, "%Y-%m-%d")

    def is_expired(self):
        """Дәрі жарамсыз ба тексереді"""
        return self.expiry_date < datetime.now()

    def days_left(self):
        """Жарамдылық мерзіміне қанша күн қалғанын есептейді"""
        delta = self.expiry_date - datetime.now()
        return delta.days

    def to_dict(self):
        """JSON жазу үшін dict түріне аударады"""
        return {
            "name": self.name,
            "quantity": self.quantity,
            "expiry_date": self.expiry_date.strftime("%Y-%m-%d")
        }
