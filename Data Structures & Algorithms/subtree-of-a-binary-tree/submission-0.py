# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:   
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
        def sol(r1,r2):
            if r1 is None and r2 is None:
                return True
            if r1 is None or r2 is None or r1.val !=r2.val:
                return False
            return sol(r1.left,r2.left) and sol(r1.right,r2.right)
        def sol1(r1):
            if r1 is None:
                return False
            if r1.val==subRoot.val:
                if sol(r1,subRoot):
                    return True
            return sol1(r1.left) or sol1(r1.right)
            
        return sol1(root)

        