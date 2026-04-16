# test_calculator.py
from calculator import divide
import pytest

def test_divide_by_zero():
  # Arrange
  num1 = 10
  num2 = 0
  
  # Act & Assert
  with pytest.raises(ZeroDivisionError):
    divide(num1, num2)