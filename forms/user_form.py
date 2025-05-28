from forms.base_form import BaseForm
class UserForm(BaseForm):
  # Collects user input for a customer and admin.
  def __init__(self):
    self.name = ''
    self.email_address = ''
    self.password = ''

  def take_input(self):
    while True:
      name = input("Enter name: ")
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
      password = input("Enter password: ")
      if self.is_field_valid(password):
          self.password = password.strip()
          break
      else:
          print("Password cannot be blank. Please enter a valid password.")
