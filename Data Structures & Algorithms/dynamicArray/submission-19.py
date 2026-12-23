import logging

logger = logging.getLogger(__name__)
logging.basicConfig(level=logging.INFO)

class DynamicArray:

    def __init__(self, capacity : int):
        if capacity < 1:
            raise ValueError('Capacity must be positive')
        self.capacity = capacity
        self.length = 0
        self._array = [0] * capacity
    
    def __repr__(self):
        return f"DynamicArray(_array={self._array}, capacity={self.capacity}, length={self.length})"

    def get(self, i : int) -> int:
        logger.debug(f"""get({self}, {i})""")
        if self.length == 0:
            raise IndexError('Cannot access index {i} from an empty array')
        if i > self.length:
            raise IndexError(f'Index out of bounds. Must be between 0 and {self.length}')
        if i < 0:
            raise IndexError('Index must be non-negative')
        return self._array[i]
    
    def set(self, i : int, n : int):
        logger.info(f"""set({self}, {i}, {n})""")
        if self.length == 0:
            raise IndexError('Cannot set element value in an empty array')
        if i > self.length - 1:
            raise IndexError(f'Index {i} is invalid. Must be between 0 and {self.length}')
        self._array[i] = n
    
    def isArrayFull(self):
        return self.length == self.capacity

    def resize(self):
        logger.info(f"""resize({self})""")
        if self.capacity == 0:
            self.capacity = 1
        new_array = [0] * self.capacity * 2
        for i in range(0, self.length):
            new_array[i] = self._array[i]
        
        self._array = new_array
        self.capacity *= 2

    def pushback(self, n : int):
        logger.info(f"""pushback({self}, {n})""")

        if self.isArrayFull():
            self.resize()
        self._array[self.length] = n
        self.length += 1
    
    def popback(self) -> int:
        logger.info(f"""popback({self})""")
        if self.length == 0:
            raise ValueError('Array is empty (cannot popback)')
        value_to_return = self.get(self.length - 1)
        self.length -= 1
        return value_to_return
    
    def getSize(self) -> int:
        logger.debug(f"""getSize({self})""")
        return self.length

    def getCapacity(self) -> int:
        logger.debug(f"""getCapacity({self})""")
        return self.capacity