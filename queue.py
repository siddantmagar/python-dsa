#FIFO
from collections import deque

class Queue:
    def __init__(self):
        self.queue=deque()
    def enqueue(self,val):
        return self.queue.appendleft(val)
    def dqueue(self):
        return self.queue.pop()
    def isEmpy(self):
        return len(self.queue)==0
    def size(self):
        return len(self.queue)
    def display(self):
        for element in self.queue:
            print(element , "\n")
    
q1=Queue()
q1.enqueue({
    'company': 'Wall Mart',
    'timestamp': '15 apr, 11.01 AM',
    'price': 131.10
})
q1.enqueue({
    'company': 'Wall Mart',
    'timestamp': '15 apr, 11.02 AM',
    'price': 132
})
q1.enqueue({
    'company': 'Wall Mart',
    'timestamp': '15 apr, 11.03 AM',
    'price': 135
})
print(q1.dqueue())
print(q1.isEmpy())
print(q1.size())
q1.display()