from db.database import prepare_database
from db.seed import create_default
from models.user_model import UserModel
from services.authentication import Authentication

def admin_menu(current_user):
  while True:
    print(f"Login successful! Welcome Admin, {current_user['name']}.")
    print("\n==== Admin Menu ====")
    print("1. View Users")
    print("2. Add new Admin")
    print("0. Logout")

    choice = input("Select an option: ")

    if choice == '1':
      print("All users:")
    elif choice == '2':
      name = input("Enter name: ")
      email_address = input("Enter email address: ")
      password = input("Enter password: ")
      UserModel().create_user(name, email_address, password, True)
    elif choice == '0':
      print("Logging out")
      break
    else:
        print("Invalid choice. Try again.")

def customer_menu(current_user):
  while True:
    print(f"Login successful! Welcome Customer, {current_user['name']}.")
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

def login_main():
  prepare_database()
  create_default()
  while True:
    print("\n==== Car Rental System ====")
    print("1. Login")
    print("2. New User")
    print("0. Exit")
    choice = input("Select an option (0-2): ")

    if choice == '1':
      email_address = input("Enter email address: ")
      password = input("Enter password: ")
      current_user = Authentication(email_address, password).login_user()
      if current_user:
        if current_user['is_admin'] == True:
          admin_menu(current_user)
        else:
          customer_menu(current_user)
    elif choice == '2':
      name = input("Enter name: ")
      email_address = input("Enter email address: ")
      password = input("Enter password: ")
      UserModel().create_user(name, email_address, password)
      current_user = Authentication(email_address, password).login_user()
      customer_menu(current_user)
    elif choice == '0':
      print("Goodbye!")
      break
    else:
      print("Invalid choice, try again.")

if __name__ == "__main__":
    login_main()