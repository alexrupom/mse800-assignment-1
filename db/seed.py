from models.user_model import UserModel
def create_default():
  create_default_admin()

def create_default_admin():
  admin_users = UserModel().find_all_by_admins()
  if any(admin_users):
    return None
  else:
    name = 'John Doe'
    email = 'admin@test.com'
    password = 'asdasd123'
    UserModel().create_user(name, email, password, True)