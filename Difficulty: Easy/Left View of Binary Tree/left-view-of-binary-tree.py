''' Structure of Binary Tree Node
class Node:
    def __init__(self, val):
        self.data = val
        self.right = None
        self.left = None '''
from collections import deque
class Solution:
    def leftView(self, root: 'Node') -> list:
        res = []
        if root is None:
            return res
        q = deque([root])
        ans = []
        while q:
            size = len(q)
            for i in range(size):
                curr = q.popleft()
                if i == 0:
                    ans.append(curr.data)
                if curr.left:
                    q.append(curr.left)
                if curr.right:
                    q.append(curr.right)
            return ans
        
        