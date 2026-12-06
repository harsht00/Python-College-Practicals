# Real-life example 3: Customers trying to book the last movie seats.
# A Lock protects the available-seat count.

import threading
import time

available_seats = 5
booking_lock = threading.Lock()

def book_ticket(customer, seats):
    global available_seats

    with booking_lock:
        print(f"{customer} is trying to book {seats} seat(s)...")
        time.sleep(0.5)

        if seats <= available_seats:
            available_seats -= seats
            print(f"Booking confirmed for {customer}. Seats left: {available_seats}")
        else:
            print(f"Sorry {customer}, only {available_seats} seat(s) are available.")

customers = [
    ("Customer A", 2),
    ("Customer B", 2),
    ("Customer C", 2),
    ("Customer D", 1),
]

threads = [
    threading.Thread(target=book_ticket, args=(name, seats))
    for name, seats in customers
]

for thread in threads:
    thread.start()

for thread in threads:
    thread.join()

print("Booking session finished. Seats remaining:", available_seats)
