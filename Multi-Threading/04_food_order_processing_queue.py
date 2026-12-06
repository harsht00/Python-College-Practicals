# Real-life example 4: A restaurant kitchen processes incoming orders.
# Queue safely shares orders between the order-taking thread and kitchen workers.

import threading
import queue
import time

orders = queue.Queue()
STOP = "STOP"

def kitchen_worker(worker_name):
    while True:
        order = orders.get()
        try:
            if order == STOP:
                print(f"{worker_name} is closing.")
                return

            print(f"{worker_name} started {order}")
            time.sleep(2)  # Simulate cooking
            print(f"{worker_name} completed {order}")
        finally:
            orders.task_done()

# Add orders before starting workers
for order in ["Pizza", "Burger", "Pasta", "Sandwich", "Biryani"]:
    orders.put(order)

workers = [
    threading.Thread(target=kitchen_worker, args=("Chef 1",)),
    threading.Thread(target=kitchen_worker, args=("Chef 2",)),
]

for worker in workers:
    worker.start()

# Wait until all food orders are processed
orders.join()

# Tell workers to stop, then wait for them
for _ in workers:
    orders.put(STOP)

orders.join()

for worker in workers:
    worker.join()

print("All restaurant orders have been handled.")
