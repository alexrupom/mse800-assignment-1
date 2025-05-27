class BranchActivityForm:
  def __init__(self):
    self.name = ''
    self.description = ''
    self.cost = ''

  def take_input(self):
    while True:
      name = input("Enter name: ")
      if self.is_field_valid(name):
          self.name = name.strip()
          break
      else:
          print("Name cannot be blank. Please enter a valid name.")
    
    while True:
      description = input("Enter description: ")
      if self.is_field_valid(description):
          self.description = description.strip()
          break
      else:
          print("Description cannot be blank. Please enter a valid description.")

    while True:
      try:
        cost = int(input("Enter cost (in NZD): "))
        if self.is_integer_field_positive(cost):
          self.cost = cost
          break
        else:
          print("Cost is invalid. Please enter a valid cost.")
      except ValueError:
        print("Cost is invalid. Please enter a valid cost.")

  def is_field_valid(self, value):
    return bool(value.strip())

  def is_integer_field_positive(self, value):
    return value > 0
