# LIFO
from collections import deque

class Stack:
    def __init__(self):
        self.cont=deque()
    def push(self,val):
        return self.cont.append(val)
    def pop(self):
        return self.cont.pop()
    def peek(self):
        return self.cont[-1]
    def isempty(self):
        if len(self.cont)==0:
            print("Empty")
        else :
            print("Not Empty")

    def size(self):
        return len(self.cont)
    def display(self):
        print(self.cont)
    
s1=Stack()
s1.push(1)
s1.push(2)
s1.push(3)
s1.push(4)
s1.push(5)
s1.pop()
print(s1.peek())
s1.isempty()
print(s1.size())
s1.display()