
class Solution:
    def postOrder(self, root):
        ans = []
        def postorder(root):
            if root is None:
                return
            postorder(root.left)
            postorder(root.right)
            ans.append(root.data)
        postorder(root)
        return ans

      
