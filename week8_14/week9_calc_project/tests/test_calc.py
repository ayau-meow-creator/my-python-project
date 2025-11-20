import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from app.calc import add, sub, mult, divide

import pytest
from app.calc import add, sub, mult, divide

def test_add():
    assert add(2, 3) == 5

def test_subtract():
    assert sub(10, 4) == 6

def test_multiply():
    assert mult(3, 5) == 15

def test_divide():
    assert divide(8, 2) == 4

def test_divide_by_zero():
    with pytest.raises(ValueError):
        divide(5, 0)
