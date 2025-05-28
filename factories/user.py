from models.user_model import UserModel

class UserFactory:
  # Creates a default admin user.
  # Should only be called if no admin users currently exist.
  @staticmethod
  def create_admin():
    # Default admin credentials (in a real app, password should be hashed and stored securely)
    default_admin = {
      'name': 'John',
      'email': 'admin@test.com',
      'password': 'asdasd123',
      'is_admin': True
    }
    # Create the admin user
    UserModel().create(
      name=default_admin['name'],
      email=default_admin['email'],
      password=default_admin['password'],
      is_admin=default_admin['is_admin']
    )
