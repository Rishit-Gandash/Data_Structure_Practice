class BSTNode:
    def delete(self, val):
        if self.val == None: return None 

        if val < self.val: 
            if self.left is not None:
                self.left = self.left.delete(val)
            return self 
    # The above block of code parses the tree until the least node is reached 
    # If the value doesn't exist, a simple None is returned, if it does, it is 
    # deleted which is handled later on. 
        
        if val > self.val: 
            if self.right is not None:
                self.right = self.right.delete(val)
            return self 
    # The above code operates in the same way, instead checking for the greatest
    # node instead of least

        if val == self.val: # We have found the node to delete, let us handle its children
            if self.right is None:
                return self.left 
    # If there is no right child, simply return the left subtree 

            if self.left is None:
                return self.right
    # ibid

            temp = self.right 
            while(temp.left is not None):
                temp = temp.left
                
            self.val = temp.val
            self.right = self.right.delete(temp.val)
            return self

    # Observe carefully, first we found the smallest node in our right subtree,
    # We did this because we knew we found the node we have to delete, naturally
    # the next biggest element will take its place, and this we find ofcourse in 
    # the right subtree, infact it is the least of the right subtree
    #
    # Then we assign the value of the current node the value of the least element 
    # and delete the element from the right subtree, note that since we handled all
    # previous cases correctly, there would be no problem in calling self.right.delete
    # reread the code with this context in mind. 
    # 
    # Note that we delete temp.val from right subtree not the temp node itself as that 
    # is how our default cases are handled 

    def __init__(self, val=None):
        self.left = None
        self.right = None
        self.val = val

    def insert(self, val):
        if not self.val:
            self.val = val
            return

        if self.val == val:
            return

        if val < self.val:
            if self.left:
                self.left.insert(val)
                return
            self.left = BSTNode(val)
            return

        if self.right:
            self.right.insert(val)
            return
        self.right = BSTNode(val)

    def get_min(self):
        current = self
        while current.left is not None:
            current = current.left
        return current.val

    def get_max(self):
        current = self
        while current.right is not None:
            current = current.right
        return current.val
