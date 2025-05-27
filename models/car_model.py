import sqlite3
from models.base_model import BaseModel

class CarModel(BaseModel):
  def create(self, manufacturer, model, year, mileage, minimum_rent_period, maximum_rent_period):
    try:
      self.create_entity(
        "INSERT INTO cars (manufacturer, model, year, mileage, minimum_rent_period, maximum_rent_period) VALUES (?, ?, ?, ?, ?, ?)",
        (manufacturer, model, year, mileage, minimum_rent_period, maximum_rent_period)
      )
    except sqlite3.IntegrityError as e:
      print("Create failed:", e)

  def update(self, manufacturer, model, year, mileage, minimum_rent_period, maximum_rent_period, id):
    try:
      self.update_entity(
        "UPDATE cars SET manufacturer = ?, model = ?, year = ?, mileage = ?, minimum_rent_period = ?, maximum_rent_period = ? WHERE id = ?",
        (manufacturer, model, year, mileage, minimum_rent_period, maximum_rent_period, id)
      )
    except sqlite3.IntegrityError as e:
      print("Update failed:", e)
  
  def delete(self, id):
    try:
      self.delete_entity("DELETE FROM cars WHERE id = ?",(id,))
    except sqlite3.IntegrityError as e:
      print("Delete failed:", e)

  def find_by_id(self, id):
    car = self.find_entity("SELECT * FROM cars WHERE id = ?", (id,))
    return car
  
  def find_all(self):
    cars = self.find_all_entities("SELECT * FROM cars")
    return cars

  def find_all_by_manufacturer(self, manufacturer):
    cars = self.find_all_entities("SELECT * FROM cars WHERE manufacturer = ?", (manufacturer,))
    return cars

  def find_all_by_model(self, model_keyword):
    cars = self.find_all_entities("SELECT * FROM cars WHERE model LIKE ?", ('%' + model_keyword + '%',))
    return cars

  def find_all_by_year(self, year):
    cars = self.find_all_entities("SELECT * FROM cars WHERE year = ?", (year,))
    return cars

  def find_all_by_is_available(self, is_available):
    cars = self.find_all_entities("SELECT * FROM cars WHERE is_available == ?", (is_available,))
    return cars
