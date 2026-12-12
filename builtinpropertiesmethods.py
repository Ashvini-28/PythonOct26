
from concurrent.futures import thread
from threading import active_count, current_thread

from threading import*
import time
#active_count()  # returns the number of threads that are currently active

def f1():
    time.sleep(5)
    print("child thread name:",current_thread().name)

def f2():
    time.sleep(5)
    print("child thread name:",current_thread().name)

print("count of active threads:",active_count())
th1=Thread(target=f1,name="python")
th2=Thread(target=f2,name="java")
th1.start()
th2.start()
print("count of active threads:",active_count())
time.sleep(18)


#ENUMERATE

def f1():
    time.sleep(5)
    print("child1 thread name:",current_thread().name)

th1=Thread(target=f1,name="child1")
th2=Thread(target=f1,name="child2")
th3=Thread(target=f1,name="child3")
th1.start()
th2.start()
th3.start()

#print(enumerate())  # returns a list of all active threads

for i in enumerate():
    time.sleep(1)
    print(i)

#IS ALIVE
def f1():
    time.sleep(5)
    print("child1 thread name:",current_thread().name)

th1=Thread(target=f1,name="child1")
th2=Thread(target=f1,name="child2")
th1.start()
th2.start()
print("is child1 alive:",th1.is_alive())
print("is child2 alive:",th2.is_alive())
time.sleep(12)
print("is child1 alive:",th1.is_alive())
print("is child2 alive:",th2.is_alive())


#join

def f1():
    for i in range(5):
        time.sleep(5)
        print("child1 thread name:",current_thread().name)

th1=Thread(target=f1)
th1.start()
th1.join(12)
for i in range(5):
    time.sleep(5)
    print("main thread name:",current_thread().name)








#identify the current thread name and change the name of the current thread

print("Current_thread name:",current_thread().name)
print("main thread name:",current_thread().ident)

def f1():
    time.sleep(2)
    print("Child1 thread name:",current_thread().name)

def f2():
    time.sleep(2)
    print("Child2 thread name:",current_thread().name)

th1=Thread(target=f1,name="python")
th2=Thread(target=f2,name="java")
th1.start()
th2.start()
print("thread1 name:",th1.ident)
print("thread2 name:",th2.ident)




print("Current_thread name:",current_thread().name)
current_thread().name="fortune"
print("main thread name:",current_thread().name)

def f1():
    current_thread().name="python"
    time.sleep(2)
    print("Child1 thread name:",current_thread().name)

def f2():
    current_thread().name="java"
    time.sleep(2)
    print("Child2 thread name:",current_thread().name)

