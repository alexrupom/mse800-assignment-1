from models.user_model import UserModel
from forms.user_form import UserForm

class AdminMenu:
  def __init__(self, current_user):
    self.current_user = current_user

  def load(self):
    while True:
      print(f"Login successful! Welcome Admin, {self.current_user['name']}.")
      print("\n==== Admin Menu ====")
      print("1. View Users")
      print("2. Add new Admin")
      print("0. Logout")

      choice = input("Select an option: ")

      if choice == '1':
        print("All users:")
      elif choice == '2':
        user_form = UserForm()
        user_form.take_input()
        UserModel().create_user(user_form.name, user_form.email_address, user_form.password, True)
        print("Admin user is added successfully!!!")
      elif choice == '0':
        print("Logging out")
        break
      else:
          print("Invalid choice. Try again.")
