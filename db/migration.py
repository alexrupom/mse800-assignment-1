def create_user_table(cursor):
  cursor.execute('''
    CREATE TABLE IF NOT EXISTS users (
      id INTEGER PRIMARY KEY AUTOINCREMENT,
      name TEXT NOT NULL,
      email TEXT NOT NULL UNIQUE,
      password TEXT NOT NULL,
      is_admin BOOLEAN NOT NULL DEFAULT FALSE
    )
  ''')

def create_car_table(cursor):
  cursor.execute('''
    CREATE TABLE IF NOT EXISTS cars (
      id INTEGER PRIMARY KEY AUTOINCREMENT,
      manufacturer TEXT NOT NULL,
      model TEXT NOT NULL,
      year INTEGER NOT NULL,
      mileage INTEGER NOT NULL,
      minimum_rent_period INTEGER NOT NULL,
      maximum_rent_period INTEGER NOT NULL,
      is_available BOOLEAN NOT NULL DEFAULT TRUE,
      branch_id INTEGER NOT NULL
    )
  ''')

def create_branch_table(cursor):
  cursor.execute('''
    CREATE TABLE IF NOT EXISTS branches (
      id INTEGER PRIMARY KEY AUTOINCREMENT,
      city TEXT NOT NULL,
      latitude INTEGER NOT NULL,
      longitude INTEGER NOT NULL
    )
  ''')
