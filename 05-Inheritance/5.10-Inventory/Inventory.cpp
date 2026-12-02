class Item:
    def __init__(self, name, weight):
        self.name = name
        self.weight = weight


class Weapon(Item):
    def __init__(self, name, weight, damage):
        super().__init__(name, weight)
        self.damage = damage


class Potion(Item):
    def __init__(self, name, weight, healing):
        super().__init__(name, weight)
        self.healing = healing


class Armor(Item):
    def __init__(self, name, weight, defense):
        super().__init__(name, weight)
        self.defense = defense


class Inventory:
    def __init__(self):
        self.items = []

    def add(self, item):
        self.items.append(item)

    def total_weight(self):
        return sum(item.weight for item in self.items)

    def of_type(self, cls):
        return [
            item for item in self.items
            if isinstance(item, cls)
        ]

    def strongest_weapon(self):
        weapons = self.of_type(Weapon)

        if not weapons:
            return None

        return max(weapons, key=lambda weapon: weapon.damage)


inventory = Inventory()

inventory.add(Weapon("Меч", 5, 50))
inventory.add(Weapon("Сокира", 7, 80))
inventory.add(Potion("Зілля здоров'я", 1, 40))
inventory.add(Armor("Броня", 10, 60))

print("Загальна вага:", inventory.total_weight())

print("\nЗброя:")
for weapon in inventory.of_type(Weapon):
    print(weapon.name, "- шкода:", weapon.damage)

strongest = inventory.strongest_weapon()

if strongest:
    print("\nНайсильніша зброя:", strongest.name)
    print("Шкода:", strongest.damage)
