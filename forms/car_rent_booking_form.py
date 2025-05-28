from forms.base_form import BaseForm
from datetime import datetime, timedelta

class CarRentBookingForm(BaseForm):
  # Collects user input for a car rent booking start and finish date. 
  # It also checks if the start and finish date matches with car minimum rent period and maximum rent period.
  def __init__(self, car):
    self.car = car
    self.start_date = ''
    self.finish_date = ''

  def take_input(self):
    while True:
      start_date = input(f"Enter start date (eg {(datetime.now() + timedelta(days=1)).strftime("%d-%m-%Y")}): ")
      formatted_start_date = self.is_valid_date(start_date)
      if formatted_start_date:
        if formatted_start_date >= datetime.now():
          self.start_date = formatted_start_date
          break
        else:
          print(f"Start date should be in future.")
      else:
        print("Start date cannot be blank. Please enter a valid date.")

    while True:
      minimum_finish_date = self.start_date + timedelta(days= self.car['minimum_rent_period'])
      maximum_finish_date = self.start_date + timedelta(days= self.car['maximum_rent_period'])
      finish_date = input(f"Enter finish date between {minimum_finish_date.strftime("%d-%m-%Y")} and {maximum_finish_date.strftime("%d-%m-%Y")}: ")
      formatted_finish_date = self.is_valid_date(finish_date)
      if formatted_finish_date:
        if minimum_finish_date <= formatted_finish_date <= maximum_finish_date:
          self.finish_date = formatted_finish_date
          break
        else:
          print(f"Finish date should be between {minimum_finish_date.strftime("%d-%m-%Y")} and {maximum_finish_date.strftime("%d-%m-%Y")}")
      else:
        print("Finish date cannot be blank. Please enter a valid date.")
