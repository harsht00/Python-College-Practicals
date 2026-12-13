from datetime import date
year = int(input("Exam year: "))
month = int(input("Exam month: "))
day = int(input("Exam day: "))
exam = date(year, month, day)
today = date.today()
remaining = (exam - today).days
if remaining > 0:
    print("Days remaining:", remaining)
elif remaining == 0:
    print("Exam is today!")
else:
    print("Exam date has passed")
