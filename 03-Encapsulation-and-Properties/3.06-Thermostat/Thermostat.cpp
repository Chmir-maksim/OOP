class Thermostat:
    def __init__(self, min_t, max_t, target):
        self.min_t = min_t
        self.max_t = max_t
        self.target = target

    @property
    def target(self):
        return self._target

    @target.setter
    def target(self, value):
        self._target = max(self.min_t, min(value, self.max_t))

    def heating_needed(self, current):
        return current < self._target


thermostat = Thermostat(10, 30, 25)

print("Цільова температура:", thermostat.target)
print(thermostat.heating_needed(18))

thermostat.target = 40
print(thermostat.target)
