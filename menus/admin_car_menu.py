from models.car_model import CarModel
from models.branch_model import BranchModel
from models.car_rent_booking_model import CarRentBooking
from models.user_model import UserModel
from forms.car_form import CarForm

class AdminCarMenu:
  # CLI for admin to manage cars. 
  def __init__(self, current_user):
    self.current_user = current_user

  def load(self):
    while True:
      print("\n==== Admin Car Menu ====")
      print("1. View All Cars")
      print("2. Create Car")
      print("3. Update Car")
      print("4. Delete Car")
      print("5. View Rent bookings")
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
          branch_id = int(input("Select branch ID: "))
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
              branch_id = int(input("Select branch ID: "))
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
            car_rent_bookings = CarRentBooking().find_all_by_car_id(car_id)
            if any(car_rent_bookings):
              print("Car cannot be delete as it is being used.")
            else:
              self.display_car(car)
              CarModel().delete(car_id)
              print("Car deleted successfully.")
            break
          else:
            print(f"Car not found ID:{car_id}")
      elif choice == '5':
        bookings = CarRentBooking().find_all()
        for booking in bookings:
          self.display_car_rent_booking(booking)

        if any(bookings):
          print("1. You would you like to Approve or Reject any car rent booking?")
          print("0. No")
          admin_car_choice = input("Select an option: ")
          if admin_car_choice == '1':
            while True:
              booking_id = int(input("Enter booking ID to approve/reject: "))
              booking = CarRentBooking().find_by_id(booking_id)
              if booking:
                self.display_car_rent_booking(booking)
                print("1. Approve")
                print("2. Reject")
                approve_choice = input("Select 1 to approve and 2 reject: ")
                if approve_choice == '1':
                  CarRentBooking().update_approved(True, booking_id)
                  print("Booking is approved successfully")
                else:
                  CarRentBooking().update_approved(False, booking_id)
                  CarModel().update_available(True, booking['car_id'])
                  print("Booking is rejected successfully. Now the car is available for rent.")
                break
              else:
                print(f"Car Rent booking not found ID:{booking_id}")
        else:
          'No car booking available'
      elif choice == '0':
        break
      else:
        print("Invalid choice. Try again.")
    
  def display_car(self, car):
    branch = BranchModel().find_by_id(car['branch_id'])
    print(f"ID: {car['id']} | Manufacturer: {car['manufacturer']} | Model: {car['model']} | Year: {car['year']} | Mileage: {car['mileage']} | Minimum Rent Period: {car['minimum_rent_period']} | Maximum Rent Period: {car['maximum_rent_period']} | Cost Per KM (in NZD): {car['cost_per_km']} | Cost Per day (in NZD): {car['cost_per_day']} |  Available: {'Yes' if car['is_available'] == 1 else 'No'} | Branch: {branch['city']}")

  def display_branch(self, branch):
    print(f"ID: {branch['id']} | City: {branch['city']}")
  
  def display_car_rent_booking(self, booking):
    car = CarModel().find_by_id(booking['car_id'])
    car_name = f"{car['manufacturer']} {car['model']}"
    start_branch = BranchModel().find_by_id(booking['start_branch_id'])
    finish_branch = BranchModel().find_by_id(booking['finish_branch_id'])
    approve_status = 'Pending' if booking['is_approved'] == None else ('Yes' if booking['is_approved'] == 1 else 'No')
    customer = UserModel().find_by_id(booking['customer_user_id'])
    print(f"ID: {booking['id']} | {car_name} | Customer: {customer['name']} | Start Branch: {start_branch['city']} | Start Date: {booking['start_date']} | Finish Branch: {finish_branch['city']} | Finish Date: {booking['finish_date']}  | Total Cost: {booking['total_cost']} | Approved: {approve_status}")
