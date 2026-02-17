class Hashtable:
    def __init__(self):
        self.max=100
        self.arr=[None for i in range (self.max)]
    
    def gethashFun(self,key):
        h=0
        for char in key :
            h += ord(char)
        return h % self.max
    def __setitem__(self,key,val):
        h=self.gethashFun(key)
        self.arr[h]=val
    def __getitem__(self,key):
        h=self.gethashFun(key)
        return self.arr[h]
    def delet(self,key):
        h=self.gethashFun(key)
        self.arr[h]=None

h1=Hashtable()
h1.__setitem__("March 1",250)
h1.__setitem__("March 2",230)
h1.__setitem__("March 3",259)
print(h1.__getitem__("March 1"))
h1["March 4"]=278
h1.delet("March 2")
print(h1.arr)
