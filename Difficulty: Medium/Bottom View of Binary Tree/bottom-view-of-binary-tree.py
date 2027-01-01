'''
Definition for Node
class Node:
    def __init__(self, val: int) -> None:
        self.data = val
        self.right = None
        self.left = None
'''

class Solution:
    def bottomView(self, root: 'Node | None') -> list[int]:
        if root is None:
            return []
        q = deque([(root,0)])
        mp = {}
        while q:
            curr,hd = q.popleft()
            mp[hd] = curr.data
            if curr.left:
                q.append((curr.left,hd - 1))
            if curr.right:
                q.append((curr.right, hd + 1))
        ans = []
        for hd in sorted(mp):
            ans.append(mp[hd])
        return ans
        