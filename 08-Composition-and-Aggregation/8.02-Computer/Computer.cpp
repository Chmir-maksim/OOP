class Component:
    def __init__(self, name, specification, price):
        self.name = name
        self.specification = specification
        self.price = price


class Computer:
    def __init__(self, cpu, ram, disk):
        self.cpu = cpu
        self.ram = ram
        self.disk = disk

    def total_price(self):
        return self.cpu.price + self.ram.price + self.disk.price

    def spec(self):
        components = [self.cpu, self.ram, self.disk]

        for component in components:
            print(
                f"{component.name}: {component.specification}, "
                f"{component.price} грн"
            )


cpu = Component("CPU", "Intel Core i5", 8000)
ram = Component("RAM", "16 GB DDR4", 2500)
disk = Component("Disk", "SSD 1 TB", 3000)

computer = Computer(cpu, ram, disk)

computer.spec()
print("Загальна ціна:", computer.total_price(), "грн")
