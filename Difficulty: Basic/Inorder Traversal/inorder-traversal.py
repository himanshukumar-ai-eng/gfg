''' Structure of Binary Tree Node
class Node:
    def __init__(self, val):
        self.data = val
        self.left = None
        self.right = None
'''

class Solution:
    def inOrder(self, root):
        ans = []
        def inorder(root):
            if root is None:
                return
            inorder(root.left)
            ans.append(root.data)
            inorder(root.right)
        inorder(root)
        return ans
       
        