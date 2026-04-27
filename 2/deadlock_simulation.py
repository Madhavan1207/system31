import threading
import time

lock1 = threading.Lock()
lock2 = threading.Lock()

def process1():
    print("Process 1: Trying to acquire Lock1")
    lock1.acquire()
    print("Process 1: Lock1 acquired")
    time.sleep(1)
    print("Process 1: Trying to acquire Lock2 (will deadlock)")
    lock2.acquire()
    print("Process 1: Lock2 acquired")
    lock2.release()
    lock1.release()

def process2():
    print("Process 2: Trying to acquire Lock2")
    lock2.acquire()
    print("Process 2: Lock2 acquired")
    time.sleep(1)
    print("Process 2: Trying to acquire Lock1 (will deadlock)")
    lock1.acquire()
    print("Process 2: Lock1 acquired")
    lock1.release()
    lock2.release()

t1 = threading.Thread(target=process1)
t2 = threading.Thread(target=process2)

t1.start()
t2.start()

t1.join()
t2.join()
