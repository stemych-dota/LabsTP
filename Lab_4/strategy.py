from abc import ABC, abstractmethod


class SortingStrategy(ABC):
    @abstractmethod
    def sort(self, array):
        pass


class BubbleSortStrategy(SortingStrategy):
    def sort(self, array):
        print("Sorting using Bubble Sort")


class QuickSortStrategy(SortingStrategy):
    def sort(self, array):
        print("Sorting using Quick Sort")


class Sorter:
    def __init__(self):
        self.strategy = None

    def setStrategy(self, strategy):
        self.strategy = strategy

    def sortArray(self, array):
        self.strategy.sort(array)


sorter = Sorter()

sorter.setStrategy(BubbleSortStrategy())
array1 = [5, 3, 8, 4, 2]
sorter.sortArray(array1)

sorter.setStrategy(QuickSortStrategy())
array2 = [5, 3, 8, 4, 2]
sorter.sortArray(array2)