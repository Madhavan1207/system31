# deadlock_prevention.py

import threading
import time

lock1 = threading.Lock()
lock2 = threading.Lock()

def process1():
    print("Process 1: Trying to acquire Lock1")
    with lock1:
        print("Process 1: Lock1 acquired")
        time.sleep(1)
        print("Process 1: Trying to acquire Lock2")
        with lock2:
            print("Process 1: Lock2 acquired")
            time.sleep(1)

def process2():
    print("Process 2: Trying to acquire Lock1")
    with lock1:
        print("Process 2: Lock1 acquired")
        time.sleep(1)
        print("Process 2: Trying to acquire Lock2")
        with lock2:
            print("Process 2: Lock2 acquired")
            time.sleep(1)

t1 = threading.Thread(target=process1)
t2 = threading.Thread(target=process2)

t1.start()
t2.start()

t1.join()
t2.join()
