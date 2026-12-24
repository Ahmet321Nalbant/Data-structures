class HashTable:
    def __init__(self, size = 8):
        self.size = size
        self.cells = [[] for _ in range(size)]
    def index(self, key):
        return sum(ord(ch) for ch in key) % self.size
    def put(self, key, value):
        cell = self.cells[self.index(key)]
        for pair in cell:
            if pair[0] == key: # İf we already have that key,
                pair[1] == value # update it's value.
                return # stops the function
        cell.append([key, value])
    def get(self, key):
        for k, v in self.cells[self.index(key)]:
            if k == key:
                return v
        return None