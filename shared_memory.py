"""
Shared Memory (Python 3.8+)

Best for:

- High performance
- Large arrays/data
- Real shared state between processes



This script demonstrates parallel processing and high-performance Inter-Process Communication (IPC) using Python's multiprocessing.

shared_memory module:

It implements a concurrent counting architecture where multiple isolated
processes directly access and modify the exact same raw memory block.

---

Key Components:

Processes: Five independent worker processes running concurrently alongside the main parent process.

IPC Shared Memory: A low-level, high-performance IPC mechanism that maps a raw byte buffer directly into the memory space of all processes.

Struct Module: A utility used to pack Python integers into raw binary bytes and unpack them back into Python data types.

Lock: A critical synchronization tool that prevents race conditions by ensuring only one process modifies the shared memory at a absolute millisecond.


---

How It Works

Allocation: The parent process reserves a 4-byte block of system memory, initialing it with a binary zero.

Modification: Each of the 5 worker processes attaches to the block by its unique name, un-packs the binary data, increments the value, and packs it back.

Synchronization: The lock forces workers to queue up sequentially during the read-write phase, ensuring all 5,000 total increments are accurately registered.

Cleanup: The parent process reads the final value from the shared buffer, closes the connection, and releases the allocated system memory back to the OS.

"""

from multiprocessing import Process, Lock
from multiprocessing.shared_memory import SharedMemory
import struct


def increment_worker(shm_name, lock, worker_id):

    shm = SharedMemory(name=shm_name)

    for _ in range(1000):

        with lock:

            # Read integer from shared memory
            current_value = struct.unpack("i", shm.buf[:4])[0]

            current_value += 1

            # write back
            shm.buf[:4] = struct.pack("i", current_value)

    print(f"Worker {worker_id} finished")

    shm.close()


if __name__ == "__main__":

    # Create shared memory block (4 bytes for integer)
    shm = SharedMemory(create=True, size=4)

    # Initialize integer = 0
    shm.buf[:4] = struct.pack("i", 0)

    lock = Lock()

    processes = [
        Process(target=increment_worker, args=(shm.name, lock, i)) for i in range(5)
    ]

    for p in processes:
        p.start()

    for p in processes:
        p.join()

    # Read final value
    final_value = struct.unpack("i", shm.buf[:4])[0]

    print(f"\nFinal counter value = {final_value}")

    # Cleanup
    shm.close()
    shm.unlink()
