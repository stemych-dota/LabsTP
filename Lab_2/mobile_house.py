from building import Building
from moveable import Moveable


class MobileHouse(Building, Moveable):
    def move(self, x, y):
        self.x = x
        self.y = y