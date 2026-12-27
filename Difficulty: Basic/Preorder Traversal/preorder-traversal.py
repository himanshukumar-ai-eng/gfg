'''Structure of Tree Node
class Node:
    def __init__(self,val):
        self.data = val
        self.left = None
        self.right = None
'''

class Solution:
    def preOrder(self, root):
        ans = []
        def preorder(root):
            if root is None:
                return
            ans.append(root.data)
            preorder(root.left)
            preorder(root.right)
        preorder(root)
        return ans
            
            
        
        
        
    
    