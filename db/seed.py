from models.user_model import UserModel
from factories.user import UserFactory

def create_default():
  create_default_admin()

def create_default_admin():
  admin_users = UserModel().find_all_by_is_admin(True)
  if any(admin_users):
    return None
  else:
    UserFactory.create_admin()
