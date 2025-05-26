import sqlite3
from models.base_model import BaseModel

class UserModel(BaseModel):
  def create_user(self, name, email, password, is_admin = False):
    try:
      self.create_entity("INSERT INTO users (name, email, password, is_admin) VALUES (?, ?, ?, ?)", (name, email, password, is_admin))
    except sqlite3.IntegrityError as e:
      print("Insert failed:", e)
  
  def update_user(self, name, email, password, id):
    try:
      self.update_entity("UPDATE users SET name = ?, email = ?, password = ? WHERE id = ?", (name, email, password, id))
    except sqlite3.IntegrityError as e:
      print("Insert failed:", e)

  def find_by_email(self, email):
    user = self.find("SELECT * FROM users WHERE email = ?", (email,))
    return user

  def find_all_by_admins(self):
    admin_users = self.find_all("SELECT * FROM users WHERE is_admin == ?", (True,))
    return admin_users

  def find_all_by_customers(self):
    customer_users = self.find_all("SELECT * FROM users WHERE is_admin == ?", (False,))
    return customer_users
  
  def search_users_by_name(self, name):
    users = self.find_all("SELECT * FROM users WHERE name LIKE ?", ('%' + name + '%',))
    return users
