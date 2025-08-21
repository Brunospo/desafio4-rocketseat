import sys
sys.path.append('../')

from typing import Dict, List
from pytest import raises
from src.calculators.calculator_4 import Calculator4

class MockRequest:
  def __init__(self, body: Dict) -> None:
    self.json = body

class MockDriverHandler():
  def mean(self, numbers: List[float]) -> float:
    return 3

def test_calculate():
  mock_request = MockRequest({ "numbers": [1, 2, 3, 4, 5] })
  calculator_4 = Calculator4(MockDriverHandler())

  response = calculator_4.calculate(mock_request)

  assert response == {'data': {'calculator': 4, 'mean': 3.0}}

def test_calculate_with_body_error():
  mock_request = MockRequest(body={'something': 1})

  calculator_4 = Calculator4(MockDriverHandler())

  with raises(Exception) as excinfo:
    calculator_4.calculate(mock_request)

  assert str(excinfo.value) == "body mal formatado!"
