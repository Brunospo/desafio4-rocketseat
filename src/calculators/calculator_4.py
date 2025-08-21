from typing import Dict, List
from flask import Request as FlaskRequest
from src.drivers.interfaces.driver_handler_iterface import DriverHandlerInterface
from src.errors.http_bad_request import HttpBadRequestError
from src.errors.http_unprocessable_entity import HttpUnprocessableEntityError

class Calculator4:
  def __init__(self, driver_handler: DriverHandlerInterface) -> None:
    self.__driver_handler = driver_handler
    
  def calculate(self, request: FlaskRequest) -> Dict:
    body = request.json
    input_data = self.__validate_body(body)
    
    mean = self.__calculate_mean(input_data)

    formated_response = self.__format_response(mean)

    return formated_response

  def __validate_body(self, body: Dict) -> List[float]:
    if "numbers" not in body:
      raise HttpUnprocessableEntityError('body mal formatado!')
    
    input_data = body["numbers"]
    return input_data
  
  def __calculate_mean(self, numbers: List[float]) -> float:
    mean = self.__driver_handler.mean(numbers)
    return mean
  
  def __format_response(self, variance: float) -> Dict:
    return {
      "data": {
        "calculator": 4,
        "mean": float(round(variance, 2))
      }
    }