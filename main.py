from db.database import prepare_database
from menus.login_menu import LoginMenu

def main_menu():
  try:
    prepare_database()
    LoginMenu.load()
  except Exception as e:
    print(f"\nAn error occurred: {e}")
    LoginMenu.load()

if __name__ == "__main__":
  main_menu()
