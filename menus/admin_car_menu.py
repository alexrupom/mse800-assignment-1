from models.car_model import CarModel
from models.branch_model import BranchModel
from forms.car_form import CarForm

class AdminCarMenu:
  def __init__(self, current_user):
    self.current_user = current_user

  def load(self):
    while True:
      print("\n==== Admin Car Menu ====")
      print("1. View All Cars")
      print("2. Create Car")
      print("3. Update Car")
      print("4. Delete Car")
      print("0. Back to Admin Menu")

      choice = input("Select an option: ")

      if choice == '1':
        print("Displaying all cars")
        cars = CarModel().find_all()
        for car in cars:
          self.display_car(car)
      elif choice == '2':
        print("Creating car")
        car_form = CarForm()
        car_form.take_input()
        branches = BranchModel().find_all()
        print("\nDisplaying all branches")
        for branch in branches:
          self.display_branch(branch)
        while True:
          branch_id = input("Select branch ID: ")
          branch = BranchModel().find_by_id(branch_id)
          if branch:
            CarModel().create(car_form.manufacturer, car_form.model, car_form.year, car_form.mileage, car_form.minimum_rent_period, car_form.maximum_rent_period, car_form.cost_per_km, car_form.cost_per_day, branch_id)
            print("Car created successfully.")
            break
          else:
            print(f"Branch is not found ID:{branch_id}")
      elif choice == '3':
        print("Updating car")
        while True:
          car_id = int(input("Enter car ID to update: "))
          car = CarModel().find_by_id(car_id)
          if car:
            self.display_car(car)
            car_form = CarForm()
            car_form.take_input()
            print("\nDisplaying all branches")
            branches = BranchModel().find_all()
            for branch in branches:
              self.display_branch(branch)
            while True:
              branch_id = input("Select branch ID: ")
              branch = BranchModel().find_by_id(branch_id)
              if branch:
                CarModel().update(car_form.manufacturer, car_form.model, car_form.year, car_form.mileage, car_form.minimum_rent_period, car_form.maximum_rent_period, car_form.cost_per_km, car_form.cost_per_day, branch_id, car_id)
                print("Car updated successfully.")
                break
              else:
                print(f"Branch is not found ID:{branch_id}")
            break
          else:
            print(f"Car not found ID:{car_id}")
      elif choice == '4':
        print("Deleting car")
        while True:
          car_id = int(input("Enter car ID to delete: "))
          car = CarModel().find_by_id(car_id)
          if car:
            self.display_car(car)
            CarModel().delete(car_id)
            print("Car deleted successfully.")
            break
          else:
            print(f"Car not found ID:{car_id}")
      elif choice == '0':
        break
      else:
        print("Invalid choice. Try again.")
    
  def display_car(self, car):
    branch = BranchModel().find_by_id(car['branch_id'])
    print(f"ID: {car['id']} | Manufacturer: {car['manufacturer']} | Model: {car['model']} | Year: {car['year']} | Mileage: {car['mileage']} | Minimum Rent Period: {car['minimum_rent_period']} | Maximum Rent Period: {car['maximum_rent_period']} | Cost Per KM (in NZD): {car['cost_per_km']} | Cost Per day (in NZD): {car['cost_per_day']} |  Available: {'Yes' if car['is_available'] == 1 else 'No'} | Branch: {branch['city']}")

  def display_branch(self, branch):
    print(f"ID: {branch['id']} | City: {branch['city']}")
