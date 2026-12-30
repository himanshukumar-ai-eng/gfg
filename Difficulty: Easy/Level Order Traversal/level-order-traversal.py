from collections import deque

class Solution:
    def levelOrder(self, root):
        if root is None:
            return []
        q = deque([root])
        ans = []
        while q:
            curr = q.popleft()
            ans.append(curr.data)
            if curr.left:
                q.append(curr.left)
            if curr.right:
                q.append(curr.right)
        return ans
            
           
    