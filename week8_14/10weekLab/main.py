import logging
from calculator import add, subtract, multiply, divide, CalculatorError

# Лог жүйесін баптау
logging.basicConfig(
    filename='logs/app.log',
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    encoding='utf-8'
)

# test
try:
    print("Қосу:", add(3, 5))
    print("Азайту:", subtract(10, 4))
    print("Көбейту:", multiply(2, 6))
    print("Бөлу:", divide(8, 2))
    print("Бөлу (қате):", divide(5, 0))
except CalculatorError as e:
    logging.critical("Бағдарлама қатесі: %s", e)
