from models.car_model import CarModel
from forms.car_form import CarForm

class AdminCarMenu:
  def __init__(self, current_user):
    self.current_user = current_user

  def load(self):
    while True:
      print("\n==== Admin Car Menu ====")
      print("1. View All Cars")
      print("2. Create new Car")
      print("3. Update Car")
      print("4. Delete Car")
      print("0. Back to Admin Menu")

      choice = input("Select an option: ")

      if choice == '1':
        print("Displaying all available cars")
        cars = CarModel().find_all_cars()
        for car in cars:
          print(f"ID: {car['id']} | Manufacturer: {car['manufacturer']} | Model: {car['model']} | Year: {car['year']} | Mileage: {car['mileage']} | Minimum Rent Period: {car['minimum_rent_period']} | Maximum Rent Period: {car['maximum_rent_period']} | Available: {'Yes' if car['is_available'] == 1 else 'No'}")
      elif choice == '2':
        print("Creating new car")
        car_form = CarForm()
        car_form.take_input()
        CarModel().create_car(car_form.manufacturer, car_form.model, car_form.year, car_form.mileage, car_form.minimum_rent_period, car_form.maximum_rent_period)
        print("Car created successfully.")
      elif choice == '0':
        break
      else:
        print("Invalid choice. Try again.")