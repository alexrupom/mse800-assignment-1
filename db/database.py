import sqlite3
from migration import create_user_table

def create_connection():
    connection = sqlite3.connect("car_rental.db")
    return connection

def create_tables():
    conn = create_connection()
    cursor = conn.cursor()
    create_user_table(cursor)
    conn.commit()
    conn.close()
