"""
Pipe

Best for:

- Two-way communication
- Parent-child messaging
- Lightweight communication


This script demonstrates parallel processing in Python using the multiprocessing module.
It implements a direct Parent-Child architecture where
two independent processes communicate over a dedicated Inter-Process Communication (IPC) channel called a Pipe.

---

Key Components:

Processes: One parent process and one child process running simultaneously in separate memory spaces.

IPC Pipe: A direct, two-way connection (parent_conn and child_conn) used to stream data across process boundaries.

Lock: A synchronization tool that ensures console print messages do not overlap or corrupt each other.

---

How It Works:

Production: The child process generates 5 messages and transmits them sequentially through its end of the pipe (child_conn.send()).

Communication: The multiprocessing.Pipe acts as a direct OS-level conduit, safely transferring serialized data between the two isolated environments.

Consumption: The parent process listens on its end of the pipe (parent_conn.recv()), blocks until data arrives, and prints each message

"""

from multiprocessing import Process, Pipe, Lock
import time


def child_process(conn, lock):
    for i in range(5):
        msg = f"Message {i} from child"

        conn.send(msg)

        with lock:
            print(f"[Child] Sent: {msg}")

        time.sleep(1)

    conn.close()


if __name__ == "__main__":
    parent_conn, child_conn = Pipe()
    lock = Lock()

    process = Process(target=child_process, args=(child_conn, lock))

    process.start()

    # Parent receives messages
    for _ in range(5):
        msg = parent_conn.recv()

        with lock:
            print(f"[Parent] Received: {msg}")

    process.join()
