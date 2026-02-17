from collections import deque
import time
import threading
class Queue:
    def __init__(self):
        self.queue=deque()
    def enqueue(self,val):
        if isinstance(val, list):
            for element in val:
                self.queue.appendleft(element)
        else:
            self.queue.appendleft(val)

    def place_order(self,val):
        if isinstance(val, list):
            print("Orders Placed")
            for element in val:
                time.sleep(0.5)
                self.queue.appendleft(element)
                print(element , "\n")
        else:
            self.queue.appendleft(val)
    
    def serveOrder(self):
        print("Orders Served")
        for element in self.queue:
            time.sleep(2)
            return self.queue.pop()



    def isEmpy(self):
        return len(self.queue)==0
    def size(self):
        return len(self.queue)
    def display(self):
        for element in self.queue:
            print(element , "\n")

o1=Queue()
# print(o1.place_order(['pizza','samosa','pasta','biryani','burger']))

s1=['pizza','samosa','pasta','biryani','burger']

t=time.time()

t1=threading.Thread(target=o1.place_order, args=(s1,))
t2=threading.Thread(target=o1.serveOrder)

t1.start()
t2.start()

t1.join()
t2.join()
#print(o1.serveOrder())
o1.display()