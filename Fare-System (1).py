# CS3 Pair Assessment: Fare System
# Authors: (Renier B. Soriano)
# Authors: (Rhonan Zeus C. Batalon)
# Section: (9-Potassium)
from abc import ABC, abstractmethod
class Vehicle(ABC):
    def __init__(self, plate_number, capacity):
        self.__plate_number = plate_number
        self.__capacity = capacity
    def get_plate_number(self):
        return self.__plate_number
    def set_plate_number(self, plate_number):
        self.__plate_number = plate_number
    def get_capacity(self):
        return self.__capacity
    def set_capacity(self, capacity):
        if isinstance(capacity, int) and capacity > 0:
            self.__capacity = capacity
        else:
            print("Invalid capacity.")
    @abstractmethod
    def compute_fare(self, distance_km):
        pass

    @abstractmethod
    def describe(self):
        pass


# ===== Jeepney class (Developer A) =====
class Jeepney(Vehicle):
    def __init__(self, plate_number, capacity, route):
        super().__init__(plate_number, capacity)
        self.__route=route
    def get_route(self):
        return self.__route
    def set_route(self, route):
        self.__route = route
    def compute_fare(self, distance_km):
        if distance_km <= 4:
            return 13.00
        else:
            return 13.00 + ((distance_km - 4) * 1.80)

    def describe(self):
        return(f"Vehicle Type: Jeepney  {self.get_plate_number()} | Route: {self.get_route()} | Seats: {self.get_capacity()} ")
# ===== Tricycle class (Developer B) =====
class Tricycle(Vehicle):
    def __init__(self, plate_number, capacity, area_served):
        super().__init__(plate_number, capacity)
        self.__area_served = area_served

    def get_area_served(self):
        return self.__area_served

    def set_area_served(self, area_served):
        self.__area_served = area_served

    def compute_fare(self, distance_km):
        if distance_km <= 2:
            return 10.00
        else:
            return 10.00 + ((distance_km - 2) * 2.50)

    def describe(self):
        return (f"Vehicle Type: Tricycle  {self.get_plate_number()} | Area Served: {self.get_area_served()} | Seats: {self.get_capacity()} ")
# ===== Test code (Part 6 only) =====
