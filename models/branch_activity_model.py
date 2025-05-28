import sqlite3
from models.base_model import BaseModel

class BranchActivityModel(BaseModel):
  # Contains methods to handle branch activity table's CRUD and queries
  def create(self, name, description, cost, branch_id):
    try:
      self.create_entity(
        "INSERT INTO branch_activities (name, description, cost, branch_id) VALUES (?, ?, ?, ?)",
        (name, description, cost, branch_id)
      )
    except sqlite3.IntegrityError as e:
      print("Create failed:", e)

  def update(self, name, description, cost, branch_id, id):
    try:
      self.update_entity(
        "UPDATE branch_activities SET name = ?, description = ?, cost = ?, branch_id = ? WHERE id = ?",
        (name, description, cost, branch_id, id)
      )
    except sqlite3.IntegrityError as e:
      print("Update failed:", e)
  
  def delete(self, id):
    try:
      self.delete_entity("DELETE FROM branch_activities WHERE id = ?",(id,))
    except sqlite3.IntegrityError as e:
      print("Delete failed:", e)

  def find_by_id(self, id):
    branch_activity = self.find_entity("SELECT * FROM branch_activities WHERE id = ?", (id,))
    return branch_activity
  
  def find_all(self):
    branch_activities = self.find_all_entities("SELECT * FROM branch_activities")
    return branch_activities

  def find_all_by_branch_id(self, branch_id):
    branch_activities = self.find_all_entities("SELECT * FROM branch_activities WHERE branch_id = ?", (branch_id,))
    return branch_activities

  def find_all_by_branch_ids(self, start_branch_id, finish_branch_id):
    branch_activities = self.find_all_entities("SELECT * FROM branch_activities WHERE branch_id IN (?, ?)", (start_branch_id, finish_branch_id,))
    return branch_activities
