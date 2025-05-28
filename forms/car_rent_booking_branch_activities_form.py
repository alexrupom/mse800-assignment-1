from forms.base_form import BaseForm
from models.branch_activity_model import BranchActivityModel
from models.branch_model import BranchModel

class CarRentBookingBranchActivities(BaseForm):
  # Collects user input for a car rent booking branch activity
  def __init__(self, start_branch, finish_branch):
    self.start_branch = start_branch
    self.finish_branch = finish_branch
    self.branch_activity = None
    self.branch_activity_id = None
  
  def take_input(self):
    while True:
      print("1. Yes")
      print("2. No")
      choice = input("\nWould like to add an activity to make your trip special?")
      if choice == '1':
        print('Branch activities options')
        branch_activities = BranchActivityModel().find_all_by_branch_ids(self.start_branch['id'], self.finish_branch['id'])
        for branch_activity in branch_activities:
          self.display_branch_activity(branch_activity)
        while True:
          branch_activity_id = int(input("\nEnter branch activity ID: "))
          branch_activity = BranchActivityModel().find_by_id(branch_activity_id)
          if branch_activity:
            self.branch_activity = branch_activity
            self.branch_activity_id = branch_activity['id']
            break
          else:
            print(f"Branch activity is not found ID:{branch_activity_id}")
        break
      else:
        break
    
  def display_branch_activity(self, branch_activity):
    branch = BranchModel().find_by_id(branch_activity['branch_id'])
    print(f"ID: {branch_activity['id']} | Name: {branch_activity['name']} | Description: {branch_activity['description']} | Cost (in NZD): {branch_activity['cost']} | Branch: {branch['city']}")
