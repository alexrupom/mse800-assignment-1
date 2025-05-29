from models.branch_activity_model import BranchActivityModel
from models.branch_model import BranchModel
from models.car_rent_booking_model import CarRentBooking
from forms.branch_activity_form import BranchActivityForm

class AdminBranchActivityMenu:
  # CLI for admin to manage branch activities
  def __init__(self, current_user):
    self.current_user = current_user

  def load(self):
    while True:
      print("\n==== Admin Branch Activity Menu ====")
      print("1. View All Branch Activities")
      print("2. Create Branch Activity")
      print("3. Update Branch Activity")
      print("4. Delete Branch Activity")
      print("0. Back to Admin Menu")

      choice = input("Select an option: ")

      if choice == '1':
        print("Displaying all branch activities")
        branch_activities = BranchActivityModel().find_all()
        for branch_activity in branch_activities:
          self.display_branch_activity(branch_activity)
      elif choice == '2':
        print("Creating branch activity")
        branch_activity_form = BranchActivityForm()
        branch_activity_form.take_input()
        branches = BranchModel().find_all()
        print("\nDisplaying all branches")
        for branch in branches:
          self.display_branch(branch)
        while True:
          branch_id = int(input("Select branch ID: "))
          branch = BranchModel().find_by_id(branch_id)
          if branch:
            BranchActivityModel().create(branch_activity_form.name, branch_activity_form.description, branch_activity_form.cost, branch_id)
            print("Branch Activity created successfully.")
            break
          else:
            print(f"Branch is not found ID:{branch_id}")

      elif choice == '3':
        print("Updating branch activity")
        while True:
          branch_activity_id = int(input("Enter branch activity ID to update: "))
          branch_activity = BranchActivityModel().find_by_id(branch_activity_id)
          if branch_activity:
            self.display_branch_activity(branch_activity)
            branch_activity_form = BranchActivityForm()
            branch_activity_form.take_input()
            branches = BranchModel().find_all()
            print("\nDisplaying all branches")
            for branch in branches:
              self.display_branch(branch)
            while True:
              branch_id = int(input("Select branch ID: "))
              branch = BranchModel().find_by_id(branch_id)
              if branch:
                BranchActivityModel().update(branch_activity_form.name, branch_activity_form.description, branch_activity_form.cost, branch_id, branch_activity_id)
                print("Branch Activity updated successfully.")
                break
              else:
                print(f"Branch is not found ID:{branch_id}")
            break
          else:
            print(f"Branch Activity not found ID:{branch_activity_id}")
      elif choice == '4':
        print("Deleting branch activity")
        while True:
          branch_activity_id = int(input("Enter branch ID to delete: "))
          branch_activity = BranchActivityModel().find_by_id(branch_activity_id)
          if branch_activity:
            bookings = CarRentBooking().find_all_by_branch_activity_id(branch_activity_id)
            if any(bookings):
              print("Branch Activity cannot be delete as it is being used.")
            else:
              self.display_branch_activity(branch_activity)
              BranchActivityModel().delete(branch_activity_id)
              print("Branch Activity deleted successfully.")
            break
          else:
            print(f"Branch Activity not found ID:{branch_activity_id}")
      elif choice == '0':
        break
      else:
        print("Invalid choice. Try again.")
    
  def display_branch_activity(self, branch_activity):
    branch = BranchModel().find_by_id(branch_activity['branch_id'])
    print(f"ID: {branch_activity['id']} | Name: {branch_activity['name']} | Description: {branch_activity['description']} | Cost (in NZD): {branch_activity['cost']} | Branch: {branch['city']}")
  
  def display_branch(self, branch):
    print(f"ID: {branch['id']} | City: {branch['city']}")
