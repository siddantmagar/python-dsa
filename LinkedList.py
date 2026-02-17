class Node:
    def __init__(self,data=None,next=None):
        self.data=data
        self.next=next
class linkedlist:
    def __init__(self):
        self.head=None

    def insertatbeginning(self,data):
        node=Node(data,self.head)
        self.head= node

    def display(self):
        if self.head is None :
            print("Linked list is empty!!!")
            return
        itr=self.head
        listr=''
        while itr:
            listr += str(itr.data) + " --> "
            itr = itr.next
        print(listr)
    
    def insertatend(self,data):
        if self.head is None :
            self.head=Node(data,None)
            return
        
        itr=self.head
        while itr.next:
            itr=itr.next
        itr.next=Node(data,None)

    def insertvalues(self,datalist):
        self.head=None
        for data in datalist:
            self.insertatend(data)

    def lenghtoff(self):
        count=0
        itr=self.head

        while itr:
            count +=1
            itr=itr.next
        return count

    def remove(self,index):
        if index < 0 or index >= self.lenghtoff():
            raise Exception("Invalid Index")
        if index == 0:
            self.head=self.head.next
            return
        
        count=0
        itr=self.head
        while itr:
            if count == index - 1 :
                itr.next=itr.next.next
            itr=itr.next
            count += 1

    def insertat(self,index,data):
        if index < 0 or index >= self.lenghtoff():
            raise Exception("Invalid Index")
        
        if index == 0:
            self.insertatbeginning(data)
            return
        itr=self.head
        count=0
        while itr:
            if count == index - 1:
                node=Node(data,itr.next)
                itr.next=node
                break
            itr=itr.next
            count += 1
    
    def insert_after_value(self, data_after, data_to_insert):
        count=0
        itr=self.head
        while itr:
            if itr.data == data_after:
                node=Node(data_to_insert,itr.next)
                itr.next=node
                return
            itr=itr.next
            
    def remove_by_value(self, data):
        if self.head is None:
            print("List is empty") 
            return
        
        if data == self.head:
            self.head=self.head.next
            return
        
        itr=self.head
        while itr.next:
            if itr.next.data == data:
                itr.next=itr.next.next
                return
            itr=itr.next



ll =linkedlist()
ll.insertvalues(["banana","mango","grapes","orange"])
ll.display()
ll.insert_after_value("mango","apple") 
ll.display()
ll.remove_by_value("orange") 
ll.display()
ll.remove_by_value("figs")
ll.display()
ll.remove_by_value("banana")
ll.remove_by_value("mango")
ll.remove_by_value("apple")
ll.remove_by_value("grapes")
ll.display()

        