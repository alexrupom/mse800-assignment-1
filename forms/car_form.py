from datetime import datetime
class CarForm:
  def __init__(self):
    self.manufacturer = ''
    self.model = ''
    self.year = ''
    self.mileage = ''
    self.minimum_rent_period = ''
    self.maximum_rent_period = ''
    self.cost_per_km = ''
    self.cost_per_day = ''

  def take_input(self):
    while True:
      manufacturer = input("Enter manufacturer: ")
      if self.is_string_field_valid(manufacturer):
        self.manufacturer = manufacturer.strip()
        break
      else:
        print("Manufacturer cannot be blank. Please enter a valid manufacturer.")

    while True:
      model = input("Enter model: ")
      if self.is_string_field_valid(model):
        self.model = model.strip()
        break
      else:
        print("Model cannot be blank. Please enter a valid model.")

    while True:
      try:
        year = int(input(f"Enter year between 2000 and {datetime.now().year}: "))
        if self.is_integer_field_positive(year) and year >= 2000 and year <= datetime.now().year:
          self.year = year
          break
        else:
          print(f"Year is invalid. Please enter a year between 2000 and {datetime.now().year}.")
      except ValueError:
        print(f"Year is invalid. Please enter a year between 2000 and {datetime.now().year}.")

    while True:
      try:
        mileage = int(input("Enter mileage: "))
        if self.is_integer_field_positive(mileage):
          self.mileage = mileage
          break
        else:
          print("Mileage is invalid. Please enter a valid mileage.")
      except ValueError:
        print("Mileage is invalid. Please enter a valid mileage.")

    while True:
      try:
        minimum_rent_period = int(input("Enter minimum rent period (in days): "))
        if self.is_integer_field_positive(minimum_rent_period):
          self.minimum_rent_period = minimum_rent_period
          break
        else:
          print("Minimum rent period is invalid. Please enter a valid minimum rent period (in days).")
      except ValueError:
        print("Minimum rent period is invalid. Please enter a valid minimum rent period (in days).")

    while True:
      try:
        maximum_rent_period = int(input("Enter maximum rent period (in days): "))
        if self.is_integer_field_positive(maximum_rent_period) and maximum_rent_period > self.minimum_rent_period:
          self.maximum_rent_period = maximum_rent_period
          break
        else:
          print("Minimum rent period is invalid. Please enter a valid maximum rent period (in days) which is more than minimum rent period.")
      except ValueError:
        print("Maximum rent period is invalid. Please enter a valid maximum rent period (in days).")

    while True:
      try:
        cost_per_km = int(input("Enter cost per KM (in NZD): "))
        if self.is_integer_field_positive(cost_per_km):
          self.cost_per_km = cost_per_km
          break
        else:
          print("Cost per KM is invalid. Please enter a valid cost per KM.")
      except ValueError:
        print("Cost per KM is invalid. Please enter a valid cost per KM.")

    while True:
      try:
        cost_per_day = int(input("Enter cost per day (in NZD): "))
        if self.is_integer_field_positive(cost_per_day):
          self.cost_per_day = cost_per_day
          break
        else:
          print("Cost per day is invalid. Please enter a valid cost per day.")
      except ValueError:
        print("Cost per day is invalid. Please enter a valid cost per day.")

  def is_string_field_valid(self, value):
    return bool(value.strip())

  def is_integer_field_positive(self, value):
    return value > 0
