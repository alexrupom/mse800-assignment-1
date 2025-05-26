from models.user_model import UserModel
from forms.user_form import UserForm
from menus.admin_car_menu import AdminCarMenu

class AdminMenu:
  def __init__(self, current_user):
    self.current_user = current_user

  def load(self):
    while True:
      print("\n==== Admin Menu ====")
      print("1. View Profile")
      print("2. Update Profile")
      print("3. View All Admins")
      print("4. Add new Admin")
      print("5. View All Customers")
      print("6. Search Customer by Name")
      print("7. Car Menu")
      print("0. Logout")

      choice = input("Select an option: ")

      if choice == '1':
        print("Displaying your profile")
        print(f"Name: {self.current_user['name']}")
        print(f"Email: {self.current_user['email']}")
      elif choice == '2':
        print("Updating profile")
        user_form = UserForm()
        user_form.take_input()
        UserModel().update_user(user_form.name, user_form.email_address, user_form.password, self.current_user['id'])
        print("Updated successfully.")
      elif choice == '3':
        print("Displaying all Admin Users")
        admins = UserModel().find_all_admins()
        for admin in admins:
          print(f"ID: {admin['id']} | Name: {admin['name']} | Email: {admin['email']}")
      elif choice == '4':
        print("Creating new admin User")
        user_form = UserForm()
        user_form.take_input()
        UserModel().create_user(user_form.name, user_form.email_address, user_form.password, True)
        print("Admin user is created successfully.")
      elif choice == '5':
        print("Displaying all customer users")
        customers = UserModel().find_all_customers()
        for customer in customers:
          print(f"ID: {customer['id']} | Name: {customer['name']} | Email: {customer['email']}")
      elif choice == '6':
        name = input("Enter name to search: ")
        customers = UserModel().search_users_by_name(name)
        print(f"Search results for: {name}")
        for customer in customers:
          print(f"ID: {customer['id']} | Name: {customer['name']} | Email: {customer['email']}")
      elif choice == '7':
        AdminCarMenu(self.current_user).load()
      elif choice == '0':
        print("Logging out")
        break
      else:
        print("Invalid choice. Try again.")
