from datetime import datetime
import re

class BaseForm:
  # Generic method to handle validated string input.
  @staticmethod
  def is_field_valid(value):
    return bool(value.strip())

  # Generic method to handle validated number input.
  @staticmethod
  def is_integer_field_positive(value):
    return value > 0
  
  # Generic method to handle validated date input.
  @staticmethod
  def is_valid_date(self, value):
    date_format = "%d-%m-%Y"
    try:
      return datetime.strptime(value, date_format)
    except ValueError:
      return False
  
  # Generic method to handle validated email input which also check if the email is in correct format with regex.
  @staticmethod
  def is_email_valid(email):
    pattern = r'^[\w\.-]+@[\w\.-]+\.\w+$'
    return re.match(pattern, email) is not None