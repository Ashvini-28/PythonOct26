#using Event object

from threading import *
import time
e=Event()

def consumer():
    print("consumer thread waiting for updation")
    e.wait()
    time.sleep(5)
    print("consumer thread got notification")

def producer():
    time.sleep(5)
    print("producer thread producing items")
    time.sleep(5)
    print("producer thread notifying consumer")
    e.set()

t1=Thread(target=consumer)
t2=Thread(target=producer)
t1.start()
t2.start()

#2.using condition object
import time
from threading import *

c=Condition()
def consumer():
    c.acquire()
    print("consumer thread waiting for updation")
    c.wait()
    time.sleep(5)
    print("consumer thread got notification")
    c.release()


def producer():
    time.sleep(5)
    c.acquire()
    print("producer thread producing items")
    time.sleep(5)
    print("producer thread notifying consumer")
    c.notify()
    c.release()

t1=Thread(target=consumer)
t2=Thread(target=producer)
t1.start()
t2.start()

#3.using queue object
from threading import *
from queue import *
from random import *
import time

q=Queue()

def producer():
    while True:
        item = randint(1,100)
        print("producer produced item:",item)
        q.put(item)
        time.sleep(5)
        print("producer finished producing item:",item)


def consumer():
    while True:
        print("consumer waiting for item")
        print("consumer consumed item:",q.get())
        time.sleep(5)
       

#FIFO Queue
from queue import*
import queue
q=queue.Queue()
q.put(10)
q.put(20)
q.put(30)
q.put(40)
print("queue elements:")
while not q.empty():
    print(q.get())



#LIFO Queue

from queue import*
import queue
q=queue.LifoQueue()

#2.priority queue

q=PriorityQueue()
q.put(3,"python")
q.put(4,"java")
q.put(1,"C++")
q.put(2,"JavaScript")

while not q.empty():
    print(q.get())