from models.user_model import UserModel
from services.authentication import Authentication

class CustomerMenu:
  def __init__(self, current_user):
    self.current_user = current_user

  def load(self):
    while True:
      print(f"Login successful! Welcome Customer, {self.current_user['name']}.")
      print("\n==== Customer Menu ====")
      print("1. View Profile")
      print("2. Browse Cars")
      print("0. Logout")

      choice = input("Select an option: ")

      if choice == '1':
        print("Displaying your profile")
      elif choice == '2':
        print("Showing available cars")
      elif choice == '0':
        print("Logging out")
        break
      else:
        print("Invalid choice. Try again.")
