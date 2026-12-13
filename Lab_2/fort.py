from building import Building
from attacker import Attacker


class Fort(Building, Attacker):
    def attack(self, unit):
        unit.receiveDamage(10)