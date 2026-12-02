# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
from collections import deque
class Solution:
    def maxDepth(self, root: Optional[TreeNode]) -> int:
        def sol(root):
            if root is None:
                return 0
            c1=sol(root.left)
            c2=sol(root.right)
            return max(c1,c2)+1
        return sol(root)


        