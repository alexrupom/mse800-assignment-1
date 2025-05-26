import re

class UserForm:
  def __init__(self):
    self.name = ''
    self.email_address = ''
    self.password = ''

  def take_input(self):
    while True:
      name = input("Enter your name: ")
      if self.is_field_valid(name):
          self.name = name.strip()
          break
      else:
          print("Name cannot be blank. Please enter a valid name.")

    while True:
      email = input("Enter email address: ")
      if self.is_email_valid(email):
        self.email_address = email
        break
      else:
        print("Invalid email format. Please try again.")

    while True:
      password = input("Enter your password: ")
      if self.is_field_valid(password):
          self.password = password.strip()
          break
      else:
          print("Password cannot be blank. Please enter a valid password.")

  def is_email_valid(self, email):
    pattern = r'^[\w\.-]+@[\w\.-]+\.\w+$'
    return re.match(pattern, email) is not None

  def is_field_valid(self, value):
    return bool(value.strip())
