from collections import deque
class Solution:
    def maxNodeLevel(self, root):
        if root is None: 
            return 0
        q = deque([root])
        ans = 0
        level = 0
        max_node = 0
        while q:
            size = len(q)
            for i in range(size):
                curr = q.popleft()
                if curr.left:
                    q.append(curr.left)
                if curr.right:
                    q.append(curr.right)
            if size > max_node:
                max_node = size
                ans = level
            level += 1
        return ans
        
       
               
                
            
           
            
        
        