class Node:
    def __init__(self, data=None, next=None, prev=None):
        self.data = data
        self.next = next
        self.prev = prev

class doublylinkedlist:
    def __init__(self):
        self.head=None

    def insertatbeginning(self,data):
        node=Node(data,self.head,None)
        if self.head is not None:
            self.head.prev = node
        
        self.head=node

    def display(self):
        if self.head is None :
            print("Linked list is empty!!!")
            return
        listr=''
        itr=self.head
        while itr:
            listr += " <-- " + str(itr.data) + " --> " 
            itr=itr.next
        print(listr)

    def displaybackward(self):
        if self.head is None :
            print("Linked list is empty!!!")
            return
        
        itr=self.head
        while itr.next:
            itr=itr.next

        listr=''
        
        while itr:
            listr += " <-- " + str(itr.data) + " -- > "
            itr=itr.prev
        print(listr)

    def insertatend(self, data):

        node = Node(data)

        if self.head is None:
            self.head = node
            return

        itr = self.head

        while itr.next:
            itr = itr.next

        itr.next = node
        node.prev = itr

 
l1=doublylinkedlist()
l1.insertatbeginning(3)
l1.insertatbeginning(5)
l1.insertatbeginning(9)
l1.insertatbeginning(7)
l1.insertatend(90)
l1.display()
l1.displaybackward()