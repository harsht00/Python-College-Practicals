# Basic: return a message based on a number
check_number = lambda number: "Even" if number % 2 == 0 else "Odd"

value = int(input("Enter a number: "))
print(check_number(value))
