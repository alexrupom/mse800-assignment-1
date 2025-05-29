from models.branch_model import BranchModel
from models.car_model import CarModel
from models.branch_activity_model import BranchActivityModel
from models.car_rent_booking_model import CarRentBooking
from forms.branch_form import BranchForm

class AdminBranchMenu:
  # CLI for admin to manage branches. 
  def __init__(self, current_user):
    self.current_user = current_user

  def load(self):
    while True:
      print("\n==== Admin Branch Menu ====")
      print("1. View All Branches")
      print("2. Create Branch")
      print("3. Update Branch")
      print("4. Delete Branch")
      print("0. Back to Admin Menu")

      choice = input("Select an option: ")

      if choice == '1':
        print("Displaying all branches")
        branches = BranchModel().find_all()
        for branch in branches:
          self.display_branch(branch)
      elif choice == '2':
        print("Creating branch")
        branch_form = BranchForm()
        branch_form.take_input()
        BranchModel().create(branch_form.city, branch_form.latitude, branch_form.longitude)
        print("Branch created successfully.")
      elif choice == '3':
        print("Updating branch")
        while True:
          branch_id = int(input("Enter branch ID to update: "))
          branch = BranchModel().find_by_id(branch_id)
          if branch:
            self.display_branch(branch)
            branch_form = BranchForm()
            branch_form.take_input()
            BranchModel().update(branch_form.city, branch_form.latitude, branch_form.longitude, branch_id)
            print("Branch updated successfully.")
            break
          else:
            print(f"Branch not found ID:{branch_id}")
      elif choice == '4':
        print("Deleting branch")
        while True:
          branch_id = int(input("Enter branch ID to delete: "))
          branch = BranchModel().find_by_id(branch_id)
          if branch:
            cars = CarModel().find_all_by_branch_id(branch_id)
            branch_activities = BranchActivityModel().find_all_by_branch_id(branch_id)
            bookings_with_start_branch = CarRentBooking().find_all_by_start_branch_id(branch_id)
            bookings_with_finish_branch = CarRentBooking().find_all_by_finish_branch_id(branch_id)
            if any(cars) or any(branch_activities) or any(bookings_with_start_branch) or any(bookings_with_finish_branch):
              print("Branch cannot be delete as it is being used.")
            else:
              self.display_branch(branch)
              BranchModel().delete(branch_id)
              print("Branch deleted successfully.")
            break
          else:
            print(f"Branch not found ID:{branch_id}")
      elif choice == '0':
        break
      else:
        print("Invalid choice. Try again.")
    
  def display_branch(self, branch):
    print(f"ID: {branch['id']} | City: {branch['city']} | Latitude: {branch['latitude']} | Longitude: {branch['longitude']}")
