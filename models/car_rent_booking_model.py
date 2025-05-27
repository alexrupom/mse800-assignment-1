import sqlite3
from models.base_model import BaseModel

class CarRentBooking(BaseModel):
  def create(self, customer_user_id, car_id, start_date, start_branch_id, finish_date, finish_branch_id, branch_activity_id, total_cost):
    try:
      self.create_entity(
        "INSERT INTO car_rent_bookings (customer_user_id, car_id, start_date, start_branch_id, finish_date, finish_branch_id, branch_activity_id, total_cost) VALUES (?, ?, ?, ?, ?, ?, ?, ?)",
        (customer_user_id, car_id, start_date, start_branch_id, finish_date, finish_branch_id, branch_activity_id, total_cost)
      )
    except sqlite3.IntegrityError as e:
      print("Create failed:", e)
  
  def update_paid(self, paid, id):
    try:
      self.update_entity(
        "UPDATE car_rent_bookings SET paid = ? WHERE id = ?",
        (paid, id)
      )
    except sqlite3.IntegrityError as e:
      print("Update failed:", e)
  
  def update_admin_approver_user_id(self, admin_approver_user_id, id):
    try:
      self.update_entity(
        "UPDATE car_rent_bookings SET admin_approver_user_id = ? WHERE id = ?",
        (admin_approver_user_id, id)
      )
    except sqlite3.IntegrityError as e:
      print("Update failed:", e)

  def find_by_id(self, id):
    car_rent_bookings = self.find_entity("SELECT * FROM car_rent_bookings WHERE id = ?", (id,))
    return car_rent_bookings
  
  def find_all(self):
    car_rent_bookings = self.find_all_entities("SELECT * FROM car_rent_bookings")
    return car_rent_bookings

  def find_all_by_customer_user_id(self, customer_user_id):
    car_rent_bookings = self.find_all_entities("SELECT * FROM car_rent_bookings WHERE customer_user_id = ?", (customer_user_id,))
    return car_rent_bookings

  def find_all_by_unapproved(self):
    car_rent_bookings = self.find_all_entities("SELECT * FROM car_rent_bookings WHERE admin_approver_user_id = ?", (None,))
    return car_rent_bookings
