records = []  # List to store all records

while True:
    print("*** Library Borrowing System ***")
    print("1. Add Record")
    print("2. Show Records")
    print("3. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        name = input("Enter borrower name: ")
        book = input("Enter book name: ")
        date = input("Enter borrowing date: ")
        records.append([name, book, date])
        print("*** Record added successfully!!")

    elif choice == "2":
        if not records:
            print("^^ No Records found!!")
        else:
            print("^^ Borrowing Records:")
            for r in records:
                print("Name:", r[0], "| Book:", r[1], "| Date:", r[2])

    elif choice == "3":
        print("** Exiting... Goodbye!")
        break

    else:
        print("!! Invalid choice. Please try again.")