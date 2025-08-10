# Create a base class Vehicle with attributes make, model, and rental_price_per_day.
# Create subclasses:
# Car → adds seats.
# Motorbike → adds engine_capacity.
# Add a method calculate_rental_cost(days) in each subclass to compute total rental price. Demonstrate renting each vehicle for a certain number of days.
class Vehicle:
    def __init__(self,make,model,rental_price_per_day):
        self.make = make
        self.model = model
        self.rental_price_per_day = rental_price_per_day
class Car(Vehicle):
    def __init__(self,make,model,rental_price_per_day,seats):
        super().__init__(make,model,rental_price_per_day)
        self.seats = seats
    def calculate_rental_cost
class Motorcycle(Vehicle):
    def __init__(self,make,model,rental_price_per_day,engine_capacity):
        super().__init__(make,model,rental_price_per_day)
        self.engine_capacity = engine_capacity
   def calculate_rental_cost(self):
       return self.rental_price_per_day * self.engine_capacity
