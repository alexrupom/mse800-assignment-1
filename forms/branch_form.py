from forms.base_form import BaseForm

class BranchForm(BaseForm):
  # Collects user input for a branch.
  def __init__(self):
    self.city = ''
    self.latitude = ''
    self.longitude = ''

  def take_input(self):
    while True:
      city = input("Enter city: ")
      if self.is_field_valid(city):
          self.city = city.strip()
          break
      else:
          print("City cannot be blank. Please enter a valid city.")

    while True:
      try:
        latitude = float(input(f"Enter city latitude: "))
        self.latitude = latitude
        break
      except ValueError:
        print(f"Latitude cannot be blank. Please enter a valid latitude.")
    
    while True:
      try:
        longitude = float(input(f"Enter city longitude: "))
        self.longitude = longitude
        break
      except ValueError:
        print(f"Longitude cannot be blank. Please enter a valid longitude.")
