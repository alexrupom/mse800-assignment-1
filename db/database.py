import sqlite3
from db.migration import (
    create_user_table,
    create_car_table,
    create_branch_table,
    create_branch_activity_table,
    create_car_rent_booking_table
)
from db.seed import create_default

# List of all table creation functions
TABLE_CREATORS = [
  create_user_table,
  create_car_table,
  create_branch_table,
  create_branch_activity_table,
  create_car_rent_booking_table
]

# Creates and returns a SQLite database connection with named row access.
def create_connection():
  connection = sqlite3.connect("db/car_rental.db")
  connection.row_factory = sqlite3.Row
  return connection

# Creates all necessary tables in the database.
def create_tables():
  with create_connection() as connection:
    cursor = connection.cursor()
    for create_table in TABLE_CREATORS:
      create_table(cursor)
    connection.commit()

# Initializes the database by creating required tables.
def prepare_database():
  create_tables()
  create_default()