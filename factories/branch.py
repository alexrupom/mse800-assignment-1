from models.branch_model import BranchModel

class BranchFactory:
    @staticmethod
    def create_branches():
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
      
      for branch in branches:
        BranchModel().create(branch['city'], branch['latitude'], branch['longitude'])
