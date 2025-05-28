import sqlite3
from models.base_model import BaseModel

class BranchModel(BaseModel):
  # Contains methods to handle branch table's CRUD and queries
  def create(self, city, latitude, longitude):
    try:
      self.create_entity(
        "INSERT INTO branches (city, latitude, longitude) VALUES (?, ?, ?)",
        (city, latitude, longitude)
      )
    except sqlite3.IntegrityError as e:
      print("Create failed:", e)

  def update(self, city, latitude, longitude, id):
    try:
      self.update_entity(
        "UPDATE branches SET city = ?, latitude = ?, longitude = ? WHERE id = ?",
        (city, latitude, longitude, id)
      )
    except sqlite3.IntegrityError as e:
      print("Update failed:", e)
  
  def delete(self, id):
    try:
      self.delete_entity("DELETE FROM branches WHERE id = ?",(id,))
    except sqlite3.IntegrityError as e:
      print("Delete failed:", e)

  def find_by_id(self, id):
    branch = self.find_entity("SELECT * FROM branches WHERE id = ?", (id,))
    return branch
  
  def find_all(self):
    branches = self.find_all_entities("SELECT * FROM branches")
    return branches

  def find_all_by_city(self, city):
    branches = self.find_all_entities("SELECT * FROM branches WHERE city = ?", (city,))
    return branches
