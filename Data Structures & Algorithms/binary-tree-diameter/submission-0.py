# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        self.maxd=float("-inf")
        def sol(r):
            if r is None:
                return 0
            l=sol(r.left)
            r=sol(r.right)
            self.maxd=max(self.maxd,l+r)
            return max(l,r)+1
        sol(root)
        return self.maxd

        