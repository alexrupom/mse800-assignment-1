import sqlite3
from models.base_model import BaseModel

class CarModel(BaseModel):
  def create(self, manufacturer, model, year, mileage, minimum_rent_period, maximum_rent_period, cost_per_km, cost_per_day, branch_id):
    try:
      self.create_entity(
        "INSERT INTO cars (manufacturer, model, year, mileage, minimum_rent_period, maximum_rent_period, cost_per_km, cost_per_day, branch_id) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)",
        (manufacturer, model, year, mileage, minimum_rent_period, maximum_rent_period, cost_per_km, cost_per_day, branch_id)
      )
    except sqlite3.IntegrityError as e:
      print("Create failed:", e)

  def update(self, manufacturer, model, year, mileage, minimum_rent_period, maximum_rent_period, cost_per_km, cost_per_day, branch_id, id):
    try:
      self.update_entity(
        "UPDATE cars SET manufacturer = ?, model = ?, year = ?, mileage = ?, minimum_rent_period = ?, maximum_rent_period = ?, cost_per_km = ?, cost_per_day = ?, branch_id = ? WHERE id = ?",
        (manufacturer, model, year, mileage, minimum_rent_period, maximum_rent_period, cost_per_km, cost_per_day, branch_id, id)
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

  def find_all_by_branch_id(self, branch_id):
    cars = self.find_all_entities("SELECT * FROM cars WHERE branch_id == ?", (branch_id,))
    return cars

  def find_all_by_branch_id_and_is_available(self, branch_id, is_available):
    cars = self.find_all_entities("SELECT * FROM cars WHERE branch_id == ? AND is_available = ?", (branch_id, is_available))
    return cars
  
  def find_for_rent(self, id, branch_id):
    car = self.find_entity("SELECT * FROM cars WHERE id = ? AND branch_id = ? AND is_available = TRUE", (id, branch_id))
    return car
