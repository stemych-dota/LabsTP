from abc import ABC, abstractmethod


class Iterator(ABC):
    @abstractmethod
    def hasNext(self):
        pass

    @abstractmethod
    def next(self):
        pass


class ArrayIterator(Iterator):
    def __init__(self, items):
        self.items = items
        self.position = 0

    def hasNext(self):
        return self.position < len(self.items)

    def next(self):
        if self.hasNext():
            item = self.items[self.position]
            self.position += 1
            return item
        raise IndexError


iterator = ArrayIterator([1, 2, 3, 4, 5])

while iterator.hasNext():
    print(iterator.next())