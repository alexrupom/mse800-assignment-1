import sqlite3
from db.migration import create_user_table

def create_connection():
  connection = sqlite3.connect("db/car_rental.db")
  connection.row_factory = sqlite3.Row
  return connection

def prepare_database():
  create_tables()

def create_tables():
  conn = create_connection()
  cursor = conn.cursor()
  create_user_table(cursor)
  conn.commit()
  conn.close()
