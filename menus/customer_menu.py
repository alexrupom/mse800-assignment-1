from models.user_model import UserModel
from forms.user_form import UserForm

class CustomerMenu:
  def __init__(self, current_user):
    self.current_user = current_user

  def load(self):
    while True:
      print("\n==== Customer Menu ====")
      print("1. View Profile")
      print("2. Update Profile")
      print("0. Logout")

      choice = input("Select an option: ")

      if choice == '1':
        print("Displaying your profile")
        self.display_user()
      elif choice == '2':
        print("Updating profile")
        self.display_user()
        user_form = UserForm()
        user_form.take_input()
        UserModel().update(user_form.name, user_form.email_address, user_form.password, self.current_user['id'])
        print("Updated successfully.")
      elif choice == '0':
        print("Logging out")
        break
      else:
        print("Invalid choice. Try again.")

  def display_user(self):
    print(f"ID: {self.current_user['id']} | Name: {self.current_user['name']} | Email: {self.current_user['email']}")
