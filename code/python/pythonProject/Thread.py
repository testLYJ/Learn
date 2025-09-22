import threading
import time


class MyThread(threading.Thread):
    def __init__(self, threadID, name):
        threading.Thread.__init__(self)
        self.threadID = threadID
        self.name = name

    def run(self):
        print(time.ctime(time.time()) + " " + self.name)
        print_time(self.threadID,self.name)
        print(time.ctime(time.time()) + " " + self.name)

def print_time(threadID, name):
    x = 5
    while x:
        print(time.ctime(time.time()) + " " + name)
        time.sleep(2)
        x -= 1

thread1 = MyThread(1, "Thread-1")
thread2 = MyThread(2, "Thread-2")
thread1.start()
thread2.start()
print("close")