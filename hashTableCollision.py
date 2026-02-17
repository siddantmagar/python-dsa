class Hashtable:
    def __init__(self):
        self.max=10
        self.arr=[ [] for i in range (self.max)]
    
    def gethashFun(self,key):
        h=0
        for char in key :
            h += ord(char)
        return h % self.max
    def __setitem__(self,key,val):
        h=self.gethashFun(key)
        found=False
        for idx,element in enumerate(self.arr[h]):
            if len(element)==2 and element[0]==key:
                self.arr[h][idx]=(key,val)
                found=True
        if not found:
            self.arr[h].append((key,val))



    def __getitem__(self,key):
        h=self.gethashFun(key)
        for element in self.arr[h]:
            if element[0]==key:
                return element[1]


    def delet(self,key):
        h=self.gethashFun(key)
        for idx,element in enumerate(self.arr[h]):
            if element[0]==key:
                del self.arr[h][idx]
    def display(self):
        for index, bucket in enumerate(self.arr):
            if bucket:
                print(index, ":", bucket)


h1=Hashtable()
h1.__setitem__("March 1",340)
h1["March 2"]=670
h1["March 3"]=370
h1["March 4"]=870
h1["March 6"]=870
h1["March 17"]=270
print(h1.arr)
h1.display()
print(h1.__getitem__("March 17"))