# Hash Table Implementation using Chaining
class HashTable:
    def __init__(self, size):
        self.size = size
        self.table = [[] for _ in range(size)]

    def hash_function(self, key):
        return key % self.size  # Division method

    def insert(self, key):
        index = self.hash_function(key)
        self.table[index].append(key)
        print("Key {} inserted at index {}".format(key, index))

    def display(self):
        print("\nHash Table:")
        for i in range(self.size):
            print(i, ":", self.table[i])

# Main Program
hash_table = HashTable(10)  # Size = 10

# Insert some keys
keys = [23, 35, 15, 20, 12, 22, 42]
for key in keys:
    hash_table.insert(key)

hash_table.display()