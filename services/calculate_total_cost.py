from math import radians, sin, cos, sqrt, atan2

class CalculateTotalCost:
  # Calculates the price for renting a car.
  def __init__(self, car, car_rent_booking_form, start_branch, finish_branch, branch_activity = None):
    self.car = car
    self.car_rent_booking_form = car_rent_booking_form
    self.start_branch = start_branch
    self.finish_branch = finish_branch
    self.branch_activity = branch_activity

  def calculate(self):
    distance_between_branches = self.calculate_haversine_distance()
    total_rent_days = (self.car_rent_booking_form.finish_date - self.car_rent_booking_form.start_date).days

    total_distance_cost = self.calculate_distance_cost(distance_between_branches)
    total_days_cost = self.calculate_days_cost(total_rent_days)

    total_rent_cost = total_distance_cost if total_distance_cost > total_days_cost else total_days_cost

    # when there is branch activity selected by customer the cost is added.
    if self.branch_activity:
      return total_rent_cost + self.branch_activity['cost']
    else:
      return total_rent_cost

  # Uses haversine to calculate distance between start and finish branch.
  # As latitude and longitude is provided for each branch we can calculate distance using those.
  def calculate_haversine_distance(self):
    radius = 6371.0

    lat1, lon1 = self.start_branch['latitude'], self.start_branch['longitude']
    lat2, lon2 = self.finish_branch['latitude'], self.finish_branch['longitude']

    lat1, lon1, lat2, lon2 = map(radians, [lat1, lon1, lat2, lon2])

    dlat = lat2 - lat1
    dlon = lon2 - lon1

    a = sin(dlat/2)**2 + cos(lat1) * cos(lat2) * sin(dlon/2)**2
    c = 2 * atan2(sqrt(a), sqrt(1 - a))
    distance = radius * c

    return round(distance)
  
  def calculate_distance_cost(self, total_rent_days):
    days_cost = total_rent_days * self.car['cost_per_day']
    return days_cost

  def calculate_days_cost(self, distance_between_branches):
    distance_cost = distance_between_branches * self.car['cost_per_km']
    return distance_cost
