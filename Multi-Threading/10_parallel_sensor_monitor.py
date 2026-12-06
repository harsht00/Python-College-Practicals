# Real-life example 10: Monitor temperature sensors in different rooms.
# Each sensor runs in its own thread and reports readings periodically.

import threading
import time
import random

stop_monitoring = threading.Event()

def monitor_sensor(room_name):
    while not stop_monitoring.is_set():
        temperature = round(random.uniform(18, 38), 1)

        if temperature > 35:
            status = "WARNING: High temperature!"
        else:
            status = "Normal"

        print(f"{room_name}: {temperature} C - {status}")

        # Wait 2 seconds, or stop early if the event is set
        if stop_monitoring.wait(2):
            break

rooms = ["Server Room", "Classroom", "Computer Lab"]

threads = [
    threading.Thread(target=monitor_sensor, args=(room,))
    for room in rooms
]

for thread in threads:
    thread.start()

try:
    input("Monitoring is running. Press Enter to stop...\n")
finally:
    stop_monitoring.set()

for thread in threads:
    thread.join()

print("All sensors have stopped.")
