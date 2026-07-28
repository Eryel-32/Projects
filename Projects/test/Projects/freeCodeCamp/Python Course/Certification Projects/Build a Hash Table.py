class HashTable:
    def __init__(self): 
        self.collection = {}

    def hash(self, key): 
        total = 0 
        for char in key: 
            total += ord(char)

        return total

    def add(self, key, value): 
        hashed = self.hash(key)

        if hashed not in self.collection: 
            self.collection[hashed] = {}

        self.collection[hashed][key] = value 

    def remove(self, key): 
        hashed = self.hash(key)

        if hashed in self.collection: 
            if key in self.collection[hashed]: 
                del self.collection[hashed][key] 

    def lookup(self, key):
        hashed = self.hash(key)

        if hashed in self.collection: 
            if key in self.collection[hashed]: 
                return self.collection[hashed][key]

        return None 