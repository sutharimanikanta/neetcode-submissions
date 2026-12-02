# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
from collections import deque
class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        def bfs(root):
            if root is None:
                return []
            q=deque([root])
            l=[]
            while q:
                ls=len(q)
                temp=[]
                for i in range(ls):
                    n=q.popleft()
                    temp.append(n.val)
                    if n.left:
                        q.append(n.left)
                    if n.right:
                        q.append(n.right)
                l.append(temp)
            return l
        return bfs(root)



        