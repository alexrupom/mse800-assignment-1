def create_user_table(cursor):
  cursor.execute('''
    CREATE TABLE IF NOT EXISTS users (
      id INTEGER PRIMARY KEY AUTOINCREMENT NOT NULL,
      name TEXT NOT NULL,
      email TEXT NOT NULL UNIQUE,
      password TEXT NOT NULL,
      is_admin BOOLEAN NOT NULL DEFAULT FALSE
    )
  ''')

def create_car_table(cursor):
  cursor.execute('''
    CREATE TABLE IF NOT EXISTS cars (
      id INTEGER PRIMARY KEY AUTOINCREMENT NOT NULL,
      manufacturer TEXT NOT NULL,
      model TEXT NOT NULL,
      year INTEGER NOT NULL,
      mileage INTEGER NOT NULL,
      minimum_rent_period INTEGER NOT NULL,
      maximum_rent_period INTEGER NOT NULL,
      cost_per_km INTEGER NOT NULL,
      cost_per_day INTEGER NOT NULL,
      is_available BOOLEAN NOT NULL DEFAULT TRUE,
      branch_id INTEGER NOT NULL
    )
  ''')

def create_branch_table(cursor):
  cursor.execute('''
    CREATE TABLE IF NOT EXISTS branches (
      id INTEGER PRIMARY KEY AUTOINCREMENT NOT NULL,
      city TEXT NOT NULL,
      latitude INTEGER NOT NULL,
      longitude INTEGER NOT NULL
    )
  ''')

def create_branch_activity_table(cursor):
  cursor.execute('''
    CREATE TABLE IF NOT EXISTS branch_activities (
      id INTEGER PRIMARY KEY AUTOINCREMENT NOT NULL,
      name TEXT NOT NULL,
      description TEXT NOT NULL,
      cost INTEGER NOT NULL,
      branch_id INTEGER NOT NULL
    )
  ''')

def create_car_rent_booking_table(cursor):
  cursor.execute('''
    CREATE TABLE IF NOT EXISTS car_rent_bookings (
      id INTEGER PRIMARY KEY AUTOINCREMENT NOT NULL,
      customer_user_id INTEGER NOT NULL,
      car_id INTEGER NOT NULL,
      start_date TEXT NOT NULL,
      start_branch_id INTEGER NOT NULL,
      finish_date TEXT NOT NULL,
      finish_branch_id INTEGER NOT NULL,
      admin_approver_user_id INTEGER,
      branch_activity_id INTEGER,
      total_cost INTEGER NOT NULL
    )
  ''')
