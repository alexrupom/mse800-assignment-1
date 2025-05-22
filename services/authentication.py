from db.database import create_connection
from models.user_model import UserModel

class Authentication:
    def __init__(self, user_email, user_password):
      self.user_email = user_email
      self.user_password = user_password

    def login_user(self):
      current_user = UserModel().find_by_email(self.user_email)
      if current_user and current_user['password'] == self.user_password:
        print(f"Login successful! Welcome, {current_user['name']}.")
        return current_user
      else:
        print("Invalid username or password.\n")
        return None
