# Real-life example 8: Track multiple deliveries concurrently.
# Each delivery has its own tracking thread.

import threading
import time
import random

def track_delivery(order_id, destination):
    stages = ["Order picked up", "Reached sorting centre", "Out for delivery", "Delivered"]

    for stage in stages:
        time.sleep(random.uniform(0.5, 1.5))
        print(f"Order {order_id} ({destination}): {stage}")

deliveries = [
    (101, "Pune"),
    (102, "Sangli"),
    (103, "Mumbai"),
]

threads = []

for order_id, destination in deliveries:
    thread = threading.Thread(
        target=track_delivery,
        args=(order_id, destination)
    )
    threads.append(thread)
    thread.start()

for thread in threads:
    thread.join()

print("All delivery tracking tasks are complete.")
