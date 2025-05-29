from db.database import create_tables
from db.seed import create_default
from menus.login_menu import LoginMenu

def main_menu():
  try:
    create_tables()
    create_default()
    LoginMenu.load()
  except Exception as e:
    print(f"\nAn error occurred: {e}")
    LoginMenu.load()

if __name__ == "__main__":
  main_menu()
