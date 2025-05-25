from models.user_model import UserModel

class UserFactory:
    @staticmethod
    def create_admin():
      name = 'John Doe'
      email = 'admin@test.com'
      password = 'asdasd123'
      UserModel().create_user(name, email, password, True)

