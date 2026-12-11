"""Level: Basic
Task: Check a username and password."""

username = input("Username: ")
password = input("Password: ")
if username == "student" and password == "python123":
    print("Login successful")
else:
    print("Invalid login")
