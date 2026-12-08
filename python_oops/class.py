import threading
import time
def task1(name):
    print("Task1 started")
    time.sleep(3)
    print(name)
    print("Task1 finished")
def task2():
    print("Task2 started")
    time.sleep(2)
    print("Task2 finished")

t1 = threading.Thread(target=task1, args=("Atharv", ))
t2 = threading.Thread(target=task2)

t1.start()
t2.start()
t1.join()
t2.join()
