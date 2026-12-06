# Real-life example 6: Check several website URLs concurrently.
# Requires an internet connection. Uses only Python's standard library.

import threading
import urllib.request
import urllib.error
import time

urls = [
    "https://www.python.org",
    "https://www.wikipedia.org",
    "https://www.google.com",
    "https://www.github.com",
]

def check_website(url):
    try:
        request = urllib.request.Request(
            url,
            headers={"User-Agent": "PythonWebsiteChecker/1.0"}
        )
        with urllib.request.urlopen(request, timeout=8) as response:
            print(f"{url} -> Online (HTTP {response.status})")
    except urllib.error.HTTPError as error:
        print(f"{url} -> Website responded with HTTP {error.code}")
    except Exception as error:
        print(f"{url} -> Could not connect: {error}")

start = time.time()
threads = []

for url in urls:
    thread = threading.Thread(target=check_website, args=(url,))
    threads.append(thread)
    thread.start()

for thread in threads:
    thread.join()

print(f"Finished checking in {time.time() - start:.2f} seconds.")
