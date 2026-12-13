from datetime import date
year = int(input("Birth year: "))
month = int(input("Birth month: "))
day = int(input("Birth day: "))
today = date.today()
dob = date(year, month, day)
age = today.year - dob.year
if (today.month, today.day) < (dob.month, dob.day):
    age -= 1
if age >= 0:
    print("Age:", age)
else:
    print("Birth date is in the future")
