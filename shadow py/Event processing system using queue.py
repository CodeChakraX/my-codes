from collections import deque

# Create an empty queue
event_queue = deque()

def add_event(event):
    event_queue.append(event)
    print("Event added:", event)

def process_event():
    if event_queue:
        event = event_queue.popleft()
        print("Processed event:", event)
    else:
        print("No events to process.")

# Main program
while True:
    print("\n1. Add Event")
    print("2. Process Event")
    print("3. Exit")

    choice = input("Enter your choice: ")

    if choice == '1':
        event = input("Enter event name: ")
        add_event(event)
    elif choice == '2':
        process_event()
    elif choice == '3':
        print("Exiting system...")
        break
    else:
        print("Invalid choice! Please try again.")