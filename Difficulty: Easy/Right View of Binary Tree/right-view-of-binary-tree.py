from collections import deque

class Solution:
    def rightView(self, root):
        ans = []

        if root is None:
            return ans

        q = deque([root])

        while q:
            size = len(q)

            for i in range(size):
                curr = q.popleft()

                if i == size - 1:
                    ans.append(curr.data)

                if curr.left:
                    q.append(curr.left)

                if curr.right:
                    q.append(curr.right)

        return ans