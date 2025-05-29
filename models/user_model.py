import sqlite3
from models.base_model import BaseModel

class UserModel(BaseModel):
  # Contains methods to handle user table's CRUD and queries
  def create(self, name, email, password, is_admin = False):
    try:
      self.create_entity("INSERT INTO users (name, email, password, is_admin) VALUES (?, ?, ?, ?)", (name, email, password, is_admin))
    except sqlite3.IntegrityError as e:
      print("Insert failed:", e)
  
  def update(self, name, email, password, id):
    try:
      self.update_entity("UPDATE users SET name = ?, email = ?, password = ? WHERE id = ?", (name, email, password, id))
    except sqlite3.IntegrityError as e:
      print("Create failed:", e)
  
  def delete(self, id):
    try:
      self.delete_entity("DELETE FROM users WHERE id = ?",(id,))
    except sqlite3.IntegrityError as e:
      print("Update failed:", e)

  def find_by_id(self, id):
    user = self.find_entity("SELECT * FROM users WHERE id = ?", (id,))
    return user

  def find_by_email(self, email):
    user = self.find_entity("SELECT * FROM users WHERE email = ?", (email,))
    return user

  def find_all(self):
    users = self.find_all_entities("SELECT * FROM users")
    return users

  def find_all_by_is_admin(self, is_admin):
    users = self.find_all_entities("SELECT * FROM users WHERE is_admin == ?", (is_admin,))
    return users
  
  def find_all_by_name(self, name):
    users = self.find_all_entities("SELECT * FROM users WHERE name LIKE ?", ('%' + name + '%',))
    return users
  
  def find_all_by_email(self, email):
    users = self.find_all_entities("SELECT * FROM users WHERE email LIKE ?", ('%' + email + '%',))
    return users
