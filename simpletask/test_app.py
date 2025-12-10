import pytest
from data_handler import load_data, save_data

def test_load_data():
    data = load_data()
    assert isinstance(data, list)

def test_save_and_load():
    test_data = [{"name": "TEST", "quantity": 5, "expiry_date": "2025-01-01"}]
    save_data(test_data)
    data = load_data()
    assert data[0]["name"] == "TEST"
    assert data[0]["quantity"] == 5

def test_quantity_is_int():
    data = load_data()
    assert isinstance(data[0]["quantity"], int)
