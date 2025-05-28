from models.user_model import UserModel
from services.authentication import Authentication
from menus.admin_menu import AdminMenu
from menus.customer_menu import CustomerMenu
from forms.user_form import UserForm

class LoginMenu:
  # CLI for both admin and customer to login. New customer can also register.
  def load():
    while True:
      print("\n==== Car Rental System ====")
      print("1. Login")
      print("2. New User")
      print("0. Exit")
      choice = input("Select an option (0-2): ")

      if choice == "1":
        email_address = input("Enter email address: ")
        password = input("Enter password: ")
        current_user = Authentication(email_address, password).login_user()
        if current_user:
          if current_user["is_admin"] == True:
            print(f"Login successful! Welcome Admin, {current_user['name']}.")
            try:
              AdminMenu(current_user).load()
            except Exception as e:
              print(f"\nAn error occurred: {e}")
              AdminMenu(current_user).load()
          else:
            print(f"Login successful! Welcome Customer, {current_user['name']}.")
            try:
              CustomerMenu(current_user).load()
            except Exception as e:
              print(f"\nAn error occurred: {e}")
              CustomerMenu(current_user).load()
      elif choice == "2":
        user_form = UserForm()
        user_form.take_input()
        UserModel().create(user_form.name, user_form.email_address, user_form.password)
        current_user = Authentication(user_form.email_address, user_form.password).login_user()
        print(f"\nWelcome Customer, {current_user['name']}.")
        CustomerMenu(current_user).load()
      elif choice == "0":
        print("Goodbye!")
        break
      else:
        print("Invalid choice, try again.")
