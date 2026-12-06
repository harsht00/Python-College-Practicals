# Real-life example 1: Calculate student results concurrently.
# Each thread processes one student's marks.

import threading
import time

students = {
    "Aarav": [78, 85, 91, 67],
    "Diya": [88, 92, 81, 95],
    "Kabir": [56, 73, 69, 80],
    "Meera": [90, 87, 94, 89],
}

def calculate_result(name, marks):
    time.sleep(1)  # Simulate time-consuming result processing
    total = sum(marks)
    average = total / len(marks)
    print(f"{name}: Total = {total}, Average = {average:.2f}%")

threads = []

for name, marks in students.items():
    thread = threading.Thread(target=calculate_result, args=(name, marks))
    threads.append(thread)
    thread.start()

for thread in threads:
    thread.join()

print("All student results have been calculated.")
