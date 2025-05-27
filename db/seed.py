from models.user_model import UserModel
from models.branch_model import BranchModel
from factories.user import UserFactory
from factories.branch import BranchFactory

def create_default():
  create_default_admin()
  create_default_branches()

def create_default_admin():
  admin_users = UserModel().find_all_by_is_admin(True)
  if any(admin_users):
    return None
  else:
    UserFactory.create_admin()

def create_default_branches():
  branches = BranchModel().find_all()
  if any(branches):
    return None
  else:
    BranchFactory.create_branches()
