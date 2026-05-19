"""

IPC (inter process communication)

Best for:

- Producer/consumer systems
- Task distribution
- Logging systems

This script demonstrates parallel processing in Python using the multiprocessing module.
It implements a classic Producer-Consumer architecture where
multiple independent processes execute tasks simultaneously
and communicate using Inter-Process Communication (IPC).

---

Key Components:

Processes: Three worker processes (producers) and one consumer process run in completely separate memory spaces.

IPC Queue: A process-safe pipeline used to pass data across process boundaries via serialization (pickling).

Lock: A synchronization tool that ensures console print messages do not overlap or corrupt each other.

---

How It Works:


Production: Each worker generates 5 random numbers and pushes them into the IPC queue.

Communication: The multiprocessing.Queue safely transfers the data from the workers' isolated environments to the consumer.

Consumption: The consumer pulls these numbers from the queue as they arrive and calculates the final total of all 15 numbers.


"""

from multiprocessing import Process, Queue, Lock
import time
import random


def worker(queue, lock, worker_id):
    for _ in range(5):
        number = random.randint(1, 100)

        # put data into the queue
        queue.put((worker_id, number))

        # Safe printing
        with lock:
            print(f"[Worker {worker_id}] produced {number}")

        time.sleep(0.5)


def consumer(queue, lock):
    total = 0

    # Receive 15 times (3 workers x 5)
    for _ in range(15):
        worker_id, number = queue.get()

        total += number

        with lock:
            print(f"[Consumer] got {number} from worker {worker_id}")

    with lock:
        print(f"\nfinal total = {total}")


if __name__ == "__main__":
    queue = Queue()
    lock = Lock()

    workers = [Process(target=worker, args=(queue, lock, i)) for i in range(3)]

    consumer_process = Process(target=consumer, args=(queue, lock))

    for w in workers:
        w.start()

    consumer_process.start()

    for w in workers:
        w.join()

    consumer_process.join()
