from models.user_model import UserModel
from models.car_rent_booking_model import CarRentBooking
from forms.user_form import UserForm
from menus.admin_car_menu import AdminCarMenu
from menus.admin_branch_menu import AdminBranchMenu
from menus.admin_branch_activity_menu import AdminBranchActivityMenu

class AdminMenu:
  # CLI for admin to manage users and have access to branch activity menu, branches menu and car menu.
  def __init__(self, current_user):
    self.current_user = current_user

  def load(self):
    while True:
      print("\n==== Admin Menu ====")
      print("1. View Profile")
      print("2. Update Profile")
      print("3. View All Users")
      print("4. Search User by Name")
      print("5. Search User by Email")
      print("6. Create User")
      print("7. Update User")
      print("8. Delete User")
      print("9. Branch Menu")
      print("10. Branch Activity Menu")
      print("11. Car Menu")
      print("0. Logout")

      choice = input("Select an option (0-9): ")

      if choice == '1':
        print("Displaying your profile")
        self.display_user(self.current_user)
      elif choice == '2':
        print("Updating profile")
        self.display_user(self.current_user)
        user_form = UserForm()
        user_form.take_input()
        UserModel().update(user_form.name, user_form.email_address, user_form.password, self.current_user['id'])
        print("Updated successfully.")
      elif choice == '3':
        print("Displaying all Users")
        users = UserModel().find_all()
        for user in users:
          self.display_user(user)
      elif choice == '4':
        name = input("Enter name to search: ")
        users = UserModel().find_all_by_name(name)
        print(f"Search results for: {name}")
        for user in users:
          self.display_user(user)
      elif choice == '5':
        email = input("Enter email to search: ")
        users = UserModel().find_all_by_email(email)
        print(f"Search results for: {email}")
        for user in users:
          self.display_user(user)
      elif choice == '6':
        print("Creating User")
        print("1. Admin")
        print("2. Customer")
        user_type = input("Select an option: ")
        is_admin = user_type == '1'
        user_form = UserForm()
        user_form.take_input()
        UserModel().create(user_form.name, user_form.email_address, user_form.password, is_admin)
        print("User is created successfully.")
      elif choice == '7':
        print("Updating user")
        while True:
          user_id = int(input("Enter user ID to update: "))
          user = UserModel().find_by_id(user_id)
          if user:
            self.display_user(user)
            user_form = UserForm()
            user_form.take_input()
            UserModel().update(user_form.name, user_form.email_address, user_form.password, user['id'])
            print("Updated successfully.")
            break
          else:
            print(f"User not found ID:{user_id}")
      elif choice == '8':
        print("Deleting user")
        while True:
          user_id = int(input("Enter user ID to delete: "))
          user = UserModel().find_by_id(user_id)
          if user:
            bookings = CarRentBooking().find_all_by_customer_user_id(user['id'])
            if any(bookings):
              print("User cannot be delete as it is being used.")
            else:
              self.display_user(user)
              UserModel().delete(user['id'])
              print("Deleted successfully.")
            break
          else:
            print(f"User not found ID:{user_id}")
      elif choice == '9':
        try:
          AdminBranchMenu(self.current_user).load()
        except Exception as e:
          print(f"\nAn error occurred: {e}")
          AdminBranchMenu(self.current_user).load()
      elif choice == '10':
        try:
          AdminBranchActivityMenu(self.current_user).load()
        except Exception as e:
          print(f"\nAn error occurred: {e}")
          AdminBranchActivityMenu(self.current_user).load()
      elif choice == '11':
        try:
          AdminCarMenu(self.current_user).load()
        except Exception as e:
          print(f"\nAn error occurred: {e}")
          AdminCarMenu(self.current_user).load()
      elif choice == '0':
        print("Logging out")
        break
      else:
        print("Invalid choice. Try again.")

  def display_user(self, user):
    print(f"ID: {user['id']} | Name: {user['name']} | Email: {user['email']} | Admin: {'Yes' if user['is_admin'] == 1 else 'No'}")
