import sqlite3
from models.base_model import BaseModel

class UserModel(BaseModel):
  def create_user(self, name, email, password, is_admin = False):
    try:
      self.create_entity("INSERT INTO users (name, email, password, is_admin) VALUES (?, ?, ?, ?)", (name, email, password, is_admin))
      print(" User added successfully.")
    except sqlite3.IntegrityError as e:
      print("Insert failed:", e)

  def find_by_email(self, email):
    try:
      user = self.find("SELECT * FROM users WHERE email = ?", (email,))
      return user
    except sqlite3.IntegrityError as e:
      print("Insert failed:", e)

  def find_all_by_admins(self):
    admin_users = self.find_all("SELECT * FROM users WHERE is_admin == ?", (True,))
    return admin_users