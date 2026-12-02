class Engine:
    def __init__(self, power):
        self.power = power
        self.running = False

    def start(self):
        self.running = True
        print("Двигун запущено")

    def stop(self):
        self.running = False
        print("Двигун зупинено")


class Car:
    def __init__(self, power):
        self.engine = Engine(power)
        self.mileage = 0

    def start(self):
        self.engine.start()

    def stop(self):
        self.engine.stop()

    def drive(self, km):
        if not self.engine.running:
            raise RuntimeError("Спочатку запустіть двигун")

        if km < 0:
            raise ValueError("Кілометри не можуть бути від'ємними")

        self.mileage += km
        print(f"Автомобіль проїхав {km} км")


car = Car(150)

car.start()
car.drive(100)
car.drive(50)
car.stop()

print("Потужність:", car.engine.power, "к.с.")
print("Пробіг:", car.mileage, "км")
