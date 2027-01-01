from collections import deque

class Solution:
    def topView(self, root) -> list[int]:
        if root is None:
            return []

        q = deque([(root, 0)])
        mp = {}

        while q:
            curr, hd = q.popleft()

            if hd not in mp:
                mp[hd] = curr.data

            if curr.left:
                q.append((curr.left, hd - 1))

            if curr.right:
                q.append((curr.right, hd + 1))

        ans = []

        for hd in sorted(mp):
            ans.append(mp[hd])

        return ans