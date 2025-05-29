from db.database import create_connection

class BaseModel:
  # Contains all generic methods for create, update, delete, find and find all which are used by children classes
  def __init__(self):
    self.conn = create_connection()
    self.cursor = self.conn.cursor()

  def create_entity(self, query, params):
    self.cursor.execute(query, params)
    self.conn.commit()
    self.conn.close()

  def update_entity(self, query, params):
    self.cursor.execute(query, params)
    self.conn.commit()
    self.conn.close()

  def delete_entity(self, query, params):
    self.cursor.execute(query, params)
    self.conn.commit()
    self.conn.close()

  def find_entity(self, query, params):
    entity = self.cursor.execute(query, params).fetchone()
    self.conn.commit()
    self.conn.close()
    return entity

  def find_all_entities(self, query, params = None):
    if params:
      entities = self.cursor.execute(query, params).fetchall()
    else:
      entities = self.cursor.execute(query).fetchall()
    self.conn.commit()
    self.conn.close()
    return entities
