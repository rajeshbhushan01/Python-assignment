""" Write a multithreaded program where multiple threads update a shared counter variable. Use Lock to prevent race conditions. """
import threading

COUNTER = 0
LOCK = threading.Lock()

INCREMENTS_PER_THREAD = 100_000
NUM_THREADS = 4

def worker():
    global COUNTER
    for _ in range(INCREMENTS_PER_THREAD):
        with LOCK:           
            COUNTER += 1

threads = [threading.Thread(target=worker) for _ in range(NUM_THREADS)]
[t.start() for t in threads]
[t.join() for t in threads]

print("Expected:", NUM_THREADS * INCREMENTS_PER_THREAD)
print("Actual  :", COUNTER)
