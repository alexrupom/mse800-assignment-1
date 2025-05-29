from models.user_model import UserModel
from models.branch_model import BranchModel
from factories.user import UserFactory
from factories.branch import BranchFactory

# Initializes the system with default admin user and branch data if not already present.
def create_default():
  create_default_admin()
  create_default_branches()

# Creates a default admin user only if no admin users currently exist.
def create_default_admin():
  admin_users = UserModel().find_all_by_is_admin(True)
  if any(admin_users):
    return None
  else:
    UserFactory.create_admin()

# Creates default branches only if no branches currently exist.
def create_default_branches():
  branches = BranchModel().find_all()
  if any(branches):
    return None
  else:
    BranchFactory.create_branches()
