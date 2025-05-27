from models.user_model import UserModel

class UserFactory:
    @staticmethod
    def create_admin():
      name = 'John'
      email = 'admin@test.com'
      password = 'asdasd123'
      UserModel().create(name, email, password, True)
