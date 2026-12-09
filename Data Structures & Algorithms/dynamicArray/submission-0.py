class DynamicArray:
    
    def __init__(self, capacity: int):
        if capacity <= 0:
            raise
        self.capacity = capacity
        self.size = 0
        self.array = [None]*capacity


    def get(self, i: int) -> int:
        # usually validate index i is valid
        return self.array[i] 


    def set(self, i: int, n: int) -> None:
        self.array[i] = n


    def pushback(self, n: int) -> None:
        # [1,3,4]
        if self.capacity == self.size:
            self.resize()
        index = self.size
        self.array[index] = n
        self.size += 1


    def popback(self) -> int:
        last_index = self.size - 1
        last_element = self.array[last_index]
        self.array[last_index] = None
        self.size -= 1
        return last_element

    def resize(self) -> None:
        if self.capacity > self.size:
            raise 
        self.capacity = self.capacity * 2
        # [2,3,4], [0,0,0,0,0,0]
        curr_array = self.array
        self.array = [None] * self.capacity
        for i in range(self.size):
            self.array[i] = curr_array[i]

    def getSize(self) -> int:
        return self.size
        
    
    def getCapacity(self) -> int:
        return self.capacity
