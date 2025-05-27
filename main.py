from db.database import prepare_database
from db.seed import create_default
from menus.login_menu import LoginMenu

def main_menu():
  prepare_database()
  create_default()
  LoginMenu.load()
  # try:
  #   prepare_database()
  #   create_default()
  #   LoginMenu.load()
  # except Exception as e:
  #   print(f"\nAn error occurred: {e}")
  #   LoginMenu.load()

if __name__ == "__main__":
  main_menu()
