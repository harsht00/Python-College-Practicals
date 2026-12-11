"""Level: Intermediate
Task: Simulate do-while: menu runs at least once."""

while True:
    print("\n1. Say hello")
    print("2. Show study tip")
    print("3. Exit")
    choice = input("Choose: ")
    if choice == "1":
        print("Hello!")
    elif choice == "2":
        print("Practise a little every day.")
    elif choice == "3":
        print("Goodbye")
        break
    else:
        print("Invalid choice")
