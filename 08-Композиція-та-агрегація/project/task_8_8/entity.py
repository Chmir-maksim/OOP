"""Ігрова сутність із компонентів."""

from project.task_8_8.attacker import Attacker
from project.task_8_8.health import Health
from project.task_8_8.mover import Mover

Component = Health | Mover | Attacker


class Entity:
    """Сутність (компонентний підхід, композиція).

    Компоненти створюються всередині сутності та назовні не видаються.
    """

    def __init__(
        self,
        name: str,
        *,
        hp: int | None = None,
        speed: int | None = None,
        damage: int | None = None,
    ) -> None:
        """Створити лише ті компоненти, для яких задано параметр."""
        if not isinstance(name, str):
            raise TypeError("Назва має бути рядком")
        if not name.strip():
            raise ValueError("Назва не може бути порожньою")
        self._name = name
        self._components: dict[type, Component] = {}
        if hp is not None:
            self._components[Health] = Health(hp)
        if speed is not None:
            self._components[Mover] = Mover(speed)
        if damage is not None:
            self._components[Attacker] = Attacker(damage)

    @property
    def name(self) -> str:
        """Назва сутності."""
        return self._name

    def has(self, component: type) -> bool:
        """Чи має сутність компонент указаного типу."""
        return component in self._components

    def _get(self, component: type) -> Component:
        """Повернути компонент; TypeError, якщо його немає."""
        if not self.has(component):
            raise TypeError(f"{self._name} не має компонента {component.__name__}")
        return self._components[component]

    @property
    def hp(self) -> int:
        """Поточне здоров'я (потрібен Health)."""
        return self._get(Health).hp

    @property
    def damage(self) -> int:
        """Сила удару (потрібен Attacker)."""
        return self._get(Attacker).damage

    @property
    def position(self) -> int:
        """Позиція (потрібен Mover)."""
        return self._get(Mover).position

    def move(self, direction: int) -> None:
        """Перемістити живу сутність (потрібен Mover)."""
        mover = self._get(Mover)
        if self.has(Health) and self.hp == 0:
            raise RuntimeError("Знищена сутність не може рухатися")
        mover.move(direction)

    def _take_damage(self, amount: int) -> None:
        """Отримати шкоду: викликається лише функцією attack."""
        self._get(Health).take_damage(amount)
