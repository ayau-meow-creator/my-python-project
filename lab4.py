class Bank:
    def __init__(self, name, balance):
        # Клиенттің аты мен балансын сақтаймыз
        self.name = name
        self.balance = balance

    @classmethod
    def from_dict(cls, data):
        # Сөздіктен мәлімет алып, жаңа клиент жасаймыз
        return cls(data['name'], data['balance'])


client_info = {'name': 'аяу', 'balance': 3000}
client = Bank.from_dict(client_info)

print(client.name)
print(client.balance)