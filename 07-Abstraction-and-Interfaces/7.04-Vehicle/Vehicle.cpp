from abc import ABC, abstractmethod


class Vehicle(ABC):
    @property
    @abstractmethod
    def max_speed(self):
        pass

    def travel_time(self, km):
        if km < 0:
            raise ValueError("Відстань не може бути від'ємною")

        return km / self.max_speed


class Car(Vehicle):
    @property
    def max_speed(self):
        return 120


class Bicycle(Vehicle):
    @property
    def max_speed(self):
        return 25


class Plane(Vehicle):
    @property
    def max_speed(self):
        return 900


vehicles = [Car(), Bicycle(), Plane()]

for vehicle in vehicles:
    print(type(vehicle).__name__)
    print("Максимальна швидкість:", vehicle.max_speed, "км/год")
    print("Час на 300 км:", round(vehicle.travel_time(300), 2), "годин")
    print()
