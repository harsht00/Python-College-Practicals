# Real-life example 9: Several employees send documents to one office printer.
# A Queue makes the printer handle one document at a time.

import threading
import queue
import time

print_jobs = queue.Queue()

def printer():
    while True:
        job = print_jobs.get()
        try:
            if job is None:
                print("Printer is shutting down.")
                return

            employee, document, pages = job
            print(f"Printing '{document}' ({pages} pages) for {employee}...")
            time.sleep(pages * 0.4)
            print(f"Finished printing '{document}' for {employee}.")
        finally:
            print_jobs.task_done()

printer_thread = threading.Thread(target=printer)
printer_thread.start()

jobs = [
    ("Aarav", "Assignment.pdf", 4),
    ("Diya", "Project_Report.docx", 6),
    ("Kabir", "Resume.pdf", 2),
    ("Meera", "Presentation.pptx", 5),
]

for job in jobs:
    print_jobs.put(job)

print_jobs.join()
print_jobs.put(None)
print_jobs.join()
printer_thread.join()

print("All print jobs completed.")
