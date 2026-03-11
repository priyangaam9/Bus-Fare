class Vehicle:
    def __init__(self, capacity):
        self.capacity = capacity
    def fare(self):
        return self.capacity * 100

class Bus(Vehicle):
    def fare(self):
        basic_fare = super().fare()  
        total_fare = basic_fare + (0.10 * basic_fare)
        return total_fare
bus = Bus(50)
print("Total bus fare is:", bus.fare())