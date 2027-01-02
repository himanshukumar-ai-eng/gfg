from collections import deque

class Solution:
    def diagonal(self, root):
        if root is None:
            return []

        q = deque([root])
        ans = []

        while q:
            curr = q.popleft()

            while curr:
                ans.append(curr.data)

                if curr.left:
                    q.append(curr.left)

                curr = curr.right

        return ans