from datetime import datetime
now = datetime.now()
print("Date:", now.strftime("%d-%m-%Y"))
print("Time:", now.strftime("%I:%M:%S %p"))
print("Weekday:", now.strftime("%A"))
print("Month:", now.strftime("%B"))
