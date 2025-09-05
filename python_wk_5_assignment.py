# Base class
class Vehicle:
    def __init__(self, brand, model, speed):
        self.brand = brand
        self.model = model
        self.speed = speed   # in km/h

    def info(self):
        print(f"🚘 Vehicle: {self.brand} {self.model}, Speed: {self.speed} km/h")

    # Polymorphic method
    def move(self):
        print(f"{self.brand} {self.model} is moving...")

# Subclass 1: Car
class Car(Vehicle):
    def __init__(self, brand, model, speed, fuel_type):
        super().__init__(brand, model, speed)
        self.fuel_type = fuel_type

    def move(self):  # polymorphism
        print(f"🚗 {self.brand} {self.model} is driving on the road at {self.speed} km/h!")

# Subclass 2: Plane
class Plane(Vehicle):
    def __init__(self, brand, model, speed, airline):
        super().__init__(brand, model, speed)
        self.airline = airline

    def move(self):  # polymorphism
        print(f"✈️ {self.brand} {self.model} from {self.airline} is flying at {self.speed} km/h!")

# Subclass 3: Boat
class Boat(Vehicle):
    def __init__(self, brand, model, speed, capacity):
        super().__init__(brand, model, speed)
        self.capacity = capacity

    def move(self):  # polymorphism
        print(f"⛵ {self.brand} {self.model} is sailing with {self.capacity} passengers at {self.speed} km/h!")

# Subclass 4: Bike
class Bike(Vehicle):
    def __init__(self, brand, model, speed, type_of_bike):
        super().__init__(brand, model, speed)
        self.type_of_bike = type_of_bike

    def move(self):  # polymorphism
        print(f"🚴 {self.brand} {self.model} ({self.type_of_bike}) is cycling at {self.speed} km/h!")


# Demo program
vehicles = [
    Car("Toyota", "Corolla", 120, "Petrol"),
    Plane("Boeing", "747", 900, "Kenya Airways"),
    Boat("Yamaha", "WaveRunner", 80, 8),
    Bike("Giant", "Escape 3", 25, "Mountain Bike")
]

for v in vehicles:
    v.info()   # Show attributes
    v.move()   # Polymorphism in action
    print("-" * 50)
