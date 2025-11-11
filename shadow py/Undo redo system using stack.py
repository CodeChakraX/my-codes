undo_stack = []
redo_stack = []

while True:
    action = input("Enter action (type/undo/redo/exit): ")

    if action == "type":
        text = input("Enter text: ")
        undo_stack.append(text)
        redo_stack.clear()
        print("Type:", text)

    elif action == "undo":
        if undo_stack:
            last = undo_stack.pop()
            redo_stack.append(last)
            print("Undo:", last)
        else:
            print("Nothing to undo")

    elif action == "redo":
        if redo_stack:
            last = redo_stack.pop()
            undo_stack.append(last)
            print("Redo:", last)
        else:
            print("Nothing to redo")

    elif action == "exit":
        break

    else:
        print("Invalid action")