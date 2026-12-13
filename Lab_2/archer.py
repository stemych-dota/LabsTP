from unit import Unit
from attacker import Attacker
from moveable import Moveable


class Archer(Unit, Attacker, Moveable):
    def attack(self, unit):
        unit.receiveDamage(10)

    def move(self, x, y):
        self.x = x
        self.y = y