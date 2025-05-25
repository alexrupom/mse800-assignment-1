import re

class UserForm:
  def __init__(self):
    self.name = ''
    self.email_address = ''
    self.password = ''

  def take_input(self):
    self.name = input("Enter your name: ")
    while True:
      email = input("Enter email address: ")
      if self.validate_email(email):
        self.email_address = email
        break
      else:
        print("Invalid email format. Please try again.")
    self.password = input("Enter password: ")

  def validate_email(self, email):
    pattern = r'^[\w\.-]+@[\w\.-]+\.\w+$'
    return re.match(pattern, email) is not None
