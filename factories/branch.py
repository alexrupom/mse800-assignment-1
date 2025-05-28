from models.branch_model import BranchModel

class BranchFactory:
  # Creates default branches in the database.
  # This method should be idempotent and only called if no branches exist.
  @staticmethod
  def create_branches():
    # Default branch data with correct data types (latitude/longitude as float)
    branches = [
      {
        'city': 'Auckland',
        'latitude': '-36.8485',
        'longitude': '174.7633'
      },
      {
        'city': 'Wellington',
        'latitude': '-41.2865',
        'longitude': '174.7762'
      }
    ]
    # Create each branch using the BranchModel
    for branch in branches:
      BranchModel().create(branch['city'], branch['latitude'], branch['longitude'])
