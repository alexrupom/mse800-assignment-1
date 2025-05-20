from db.database import create_tables

def menu():
  print("\n==== Car Rental System ====")
  print("1. Login")
  print("2. New User")
  print("0. Exit")

def main():
  create_tables()
  while True:
    menu()
    choice = input("Select an option (0-2): ")
    if choice == '1':
      email_address = input("Enter email address: ")
      password = input("Enter password: ")
      login_user(email_address, password)
    elif choice == '2':
      users = view_users()
      for user in users:
          print(user)

    elif choice == '0':
      print("Goodbye!")
      break
    else:
      print("Invalid choice, try again.")