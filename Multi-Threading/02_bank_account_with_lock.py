# Real-life example 2: Multiple ATMs accessing one bank account.
# A Lock prevents two threads from changing the balance at the same time.

import threading
import time

balance = 5000
account_lock = threading.Lock()

def withdraw(atm_name, amount):
    global balance

    with account_lock:
        print(f"{atm_name} is checking the balance...")
        time.sleep(1)

        if balance >= amount:
            balance -= amount
            print(f"{atm_name}: Withdrawn Rs.{amount}. Balance = Rs.{balance}")
        else:
            print(f"{atm_name}: Not enough balance. Balance = Rs.{balance}")

threads = [
    threading.Thread(target=withdraw, args=("ATM 1", 3500)),
    threading.Thread(target=withdraw, args=("ATM 2", 2500)),
    threading.Thread(target=withdraw, args=("ATM 3", 1000)),
]

for thread in threads:
    thread.start()

for thread in threads:
    thread.join()

print("Final bank balance:", balance)
