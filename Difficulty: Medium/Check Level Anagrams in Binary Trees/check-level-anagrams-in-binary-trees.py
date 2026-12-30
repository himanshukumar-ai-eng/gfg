from collections import deque

class Solution:
    def areAnagrams(self, root1, root2):

        if not root1 and not root2:
            return True

        if not root1 or not root2:
            return False

        q1 = deque([root1])
        q2 = deque([root2])

        while q1 and q2:

            size1 = len(q1)
            size2 = len(q2)

            if size1 != size2:
                return False

            ans1 = []
            ans2 = []

            for i in range(size1):

                curr1 = q1.popleft()
                curr2 = q2.popleft()

                ans1.append(curr1.data)
                ans2.append(curr2.data)

                if curr1.left:
                    q1.append(curr1.left)

                if curr1.right:
                    q1.append(curr1.right)

                if curr2.left:
                    q2.append(curr2.left)

                if curr2.right:
                    q2.append(curr2.right)

            ans1.sort()
            ans2.sort()

            if ans1 != ans2:
                return False

        return not q1 and not q2