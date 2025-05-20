from db.database import create_connection
import sqlite3

def login_user(email_address, password):
  conn = create_connection()
  cursor = conn.cursor()
  cursor.execute("SELECT * FROM users WHERE email_address = ? AND password = ?", (email_address + '%', password))
