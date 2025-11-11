# Hash Table Implementation with Linear Probing

class HashTable:
    def __init__(self, size):
        self.size = size
        self.table = [None] * size

    def hash_function(self, key):
        return key % self.size  # Division method

    def insert(self, key):
        index = self.hash_function(key)
        start_index = index

        while self.table[index] is not None:
            index = (index + 1) % self.size
            if index == start_index:
                print("Hash Table is full! Cannot insert key:", key)
                return

        self.table[index] = key
        print(f"Key {key} inserted at index {index}")

    def display(self):
        print("\nHash Table:")
        for i, key in enumerate(self.table):
            print(i, ":", key)

# Main Program
hash_table = HashTable(10)  # Size = 10

# Insert some keys
keys = [25, 35, 15, 20, 12, 22, 42]
for key in keys:
    hash_table.insert(key)

hash_table.display()