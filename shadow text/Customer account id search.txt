# Function for Linear Search
def linear_search(accounts, key):
    for i in range(len(accounts)):
        if accounts[i] == key:
            return i
    return -1

# Function for Binary Search
def binary_search(accounts, key):
    low = 0
    high = len(accounts) - 1

    while low <= high:
        mid = (low + high) // 2
        if accounts[mid] == key:
            return mid
        elif accounts[mid] < key:
            low = mid + 1
        else:
            high = mid - 1
    return -1

# Main Program
accounts = [101, 105, 110, 115, 120, 125, 130]
print("Customer Account IDs:", accounts)

key = int(input("Enter Account ID to search: "))

# Linear Search
pos = linear_search(accounts, key)
if pos != -1:
    print(f"✓ Linear Search: Account ID found at position {pos + 1}")
else:
    print("✗ Linear Search: Account ID not found")

# Binary Search
pos = binary_search(accounts, key)
if pos != -1:
    print(f"✓ Binary Search: Account ID found at position {pos + 1}")
else:
    print("✗ Binary Search: Account ID not found")