class Solution:
    def boundaryTraversal(self, root):
        if root is None:
            return []

        if root.left is None and root.right is None:
            return [root.data]

        ans = [root.data]

        # Left Boundary
        curr = root.left

        while curr:
            if curr.left or curr.right:
                ans.append(curr.data)

            if curr.left:
                curr = curr.left
            else:
                curr = curr.right

        # Leaf Nodes
        def addLeaves(node):
            if node is None:
                return

            if node.left is None and node.right is None:
                ans.append(node.data)
                return

            addLeaves(node.left)
            addLeaves(node.right)

        addLeaves(root)

        # Right Boundary
        curr = root.right
        temp = []

        while curr:
            if curr.left or curr.right:
                temp.append(curr.data)

            if curr.right:
                curr = curr.right
            else:
                curr = curr.left

        ans.extend(temp[::-1])

        return ans