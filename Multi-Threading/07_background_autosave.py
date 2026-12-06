# Real-life example 7: Simulate an editor that autosaves in the background.
# The main program remains responsive while a background thread saves.

import threading
import time

document_text = "My college project notes"
document_lock = threading.Lock()
stop_event = threading.Event()

def autosave():
    while not stop_event.is_set():
        # Wait up to 3 seconds, but stop immediately if requested
        if stop_event.wait(3):
            break

        with document_lock:
            with open("autosaved_notes.txt", "w", encoding="utf-8") as file:
                file.write(document_text)
            print("Background autosave completed.")

save_thread = threading.Thread(target=autosave, daemon=True)
save_thread.start()

print("Editor started. Type your notes. Type 'exit' to close.")

while True:
    new_text = input("You: ")

    if new_text.lower() == "exit":
        break

    with document_lock:
        document_text += "\n" + new_text

stop_event.set()
save_thread.join()

# Save one final time before closing
with document_lock:
    with open("autosaved_notes.txt", "w", encoding="utf-8") as file:
        file.write(document_text)

print("Final save completed. Notes saved in autosaved_notes.txt.")
