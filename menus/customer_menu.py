from models.user_model import UserModel
from models.car_model import CarModel
from models.branch_model import BranchModel
from models.car_rent_booking_model import CarRentBooking
from forms.user_form import UserForm
from forms.car_rent_booking_form import CarRentBookingForm
from forms.car_rent_booking_branch_activities_form import CarRentBookingBranchActivities
from services.calculate_total_cost import CalculateTotalCost

class CustomerMenu:
  # CLI for customer to manage own profile and view and rent a car.
  def __init__(self, current_user):
    self.current_user = current_user

  def load(self):
    while True:
      print("\n==== Customer Menu ====")
      print("1. View Profile")
      print("2. Update Profile")
      print("3. View Available Cars")
      print("4. Rent A Car")
      print("5. View Car Rent bookings")
      print("0. Logout")

      choice = input("Select an option: ")

      if choice == '1':
        print("Displaying your profile")
        self.display_user()
      elif choice == '2':
        print("Updating profile")
        self.display_user()
        user_form = UserForm()
        user_form.take_input()
        UserModel().update(user_form.name, user_form.email_address, user_form.password, self.current_user['id'])
        print("Updated successfully.")
      elif choice == '3':
        print("Displaying all available cars")
        cars = CarModel().find_all_by_is_available(True)
        for car in cars:
          self.display_car(car)
      elif choice == '4':
        print("\nDisplaying all branches")
        branches = BranchModel().find_all()
        for branch in branches:
          self.display_branch(branch)
        while True:
          start_branch_id = int(input("Select ID of branch from which you would like to start: "))
          start_branch = BranchModel().find_by_id(start_branch_id)
          finish_branch_id = int(input("Select ID of branch from which you would like to finish: "))
          finish_branch = BranchModel().find_by_id(finish_branch_id)
          if start_branch and finish_branch:
            print(f"\nDisplaying all available cars in branch: {start_branch['city']}")
            cars = CarModel().find_all_by_branch_id_and_is_available(start_branch_id, True)
            if any(cars):
              for car in cars:
                self.display_car(car)
              while True:
                car_id = int(input("Select ID of car that you would like to rent: "))
                car = CarModel().find_for_rent(car_id, start_branch_id)
                if car:
                  car_rent_booking_form = CarRentBookingForm(car)
                  car_rent_booking_form.take_input()
                  car_rent_booking_branch_activity_form = CarRentBookingBranchActivities(start_branch, finish_branch)
                  car_rent_booking_branch_activity_form.take_input()
                  total_cost = CalculateTotalCost(car, car_rent_booking_form, start_branch, finish_branch, car_rent_booking_branch_activity_form.branch_activity).calculate()
                  CarRentBooking().create(self.current_user['id'], car_id, car_rent_booking_form.start_date.strftime("%d-%m-%Y"), start_branch_id, car_rent_booking_form.finish_date.strftime("%d-%m-%Y"), finish_branch_id, car_rent_booking_branch_activity_form.branch_activity_id, total_cost)
                  CarModel().update_available(False, car['id'])
                  print("Car is rented successfully. Please wait for admin approval")
                  break
                else:
                  print(f"Car is not found ID: {car_id}")
            else:
              print("Sorry no cars are currently available")
            break
          else:
            if start_branch:
              print(f"Branch is not found ID: {finish_branch_id}")
            elif finish_branch:
              print(f"Branch is not found ID: {start_branch_id}")
            else:
              print(f"Branch is not found IDs: {start_branch_id} and {finish_branch_id}")
      elif choice == '5':
        bookings = CarRentBooking().find_all_by_customer_user_id(self.current_user['id'])
        if any(bookings):
          for booking in bookings:
            self.display_car_rent_booking(booking)
          print("Payment is done at the branch you start your")
        else:
          print('No car rent booking')
      elif choice == '0':
        print("Logging out")
        break
      else:
        print("Invalid choice. Try again.")

  def display_user(self):
    print(f"ID: {self.current_user['id']} | Name: {self.current_user['name']} | Email: {self.current_user['email']}")
  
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
    print(f"ID: {booking['id']} | {car_name} | Start Branch: {start_branch['city']} | Start Date: {booking['start_date']} | Finish Branch: {finish_branch['city']} | Finish Date: {booking['finish_date']}  | Total Cost: {booking['total_cost']} | Approved: {approve_status}")
