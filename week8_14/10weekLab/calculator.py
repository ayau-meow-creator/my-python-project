import logging

class CalculatorError(Exception):

    pass

def add(a, b):
    logging.info("add : a=%s, b=%s", a, b)
    return a + b

def subtract(a, b):
    logging.info("subtract: a=%s, b=%s", a, b)
    return a - b

def multiply(a, b):
    logging.info("multiply : a=%s, b=%s", a, b)
    return a * b

def divide(a, b):
    logging.info("divide : a=%s, b=%s", a, b)
    if b == 0:
        logging.error("Қате: нөлге бөлу әрекеті!")
        raise CalculatorError("Нөлге бөлуге болмайды")
    return a / b
