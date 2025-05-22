import sqlite3
from models.base_model import BaseModel

class UserModel(BaseModel):
  def find_by_email(self, email):
    try:
      user = self.find("SELECT * FROM users WHERE email = ?", (email,))
      return user
    except sqlite3.IntegrityError as e:
      print("Insert failed:", e)

  def create_customer(self, name, email, password):
    try:
      self.create_entity("INSERT INTO users (name, email, password) VALUES (?, ?, ?)", (name, email, password))
      print(" User added successfully.")
    except sqlite3.IntegrityError as e:
      print("Insert failed:", e)
