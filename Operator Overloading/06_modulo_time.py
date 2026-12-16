class TimeInMinutes:
    def __init__(self, minutes):
        self.minutes = minutes
    def __mod__(self, divisor):
        return self.minutes % divisor
    def __str__(self):
        return f"{self.minutes // 60} hours and {self.minutes % 60} minutes"

duration = TimeInMinutes(145)
print("Duration:", duration)
print("Remaining minutes:", duration % 60)
