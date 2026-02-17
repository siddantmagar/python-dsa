class BinarySearchTree:
    def __init__(self,data):
        self.data=data
        self.left=None
        self.right=None
    def add_child(self,data):
        if self.data == data:
            return
        if data < self.data:
            if self.left:
                self.left.add_child(data)
            else:
                self.left=BinarySearchTree(data)
        else:
            if self.right:
                self.right.add_child(data)
            else:
                self.right=BinarySearchTree(data)

    def inorder_traversal(self):
        element=[]

        if self.left:
            element += self.left.inorder_traversal()

        element.append(self.data)

        if self.right:
            element += self.right.inorder_traversal()

        return element
    
    def search(self,val):
        if self.data == val:
            return True
        if val < self.data:
            if self.left:
                return self.left.search(val)
            else:
                return False
        if val > self.data :
            if self.right:
                return self.right.search(val)
            else:
                return False
            
    def min(self):
        if self.left is None:
            return self.data
        return self.left.min()
    
    def max(self):
        if self.right is None:
            return self.data
        return self.right.max()


    
def buildtree(element):
    root=BinarySearchTree(element[0])
    for i in range(1,len(element)):
        root.add_child(element[i])

    return root
def sum_tree(element):
    tree = buildtree(element)
    return sum(tree.inorder_traversal())


if __name__ == '__main__':
    num=[23,45,65,12,45,67,89,54]
    num_tree=buildtree(num)
    print(num_tree.inorder_traversal())
    print(num_tree.search(54))
    print(num_tree.max())
    print(num_tree.min())
    print(sum_tree(num))
