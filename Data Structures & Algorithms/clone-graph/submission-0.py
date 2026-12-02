"""
# Definition for a Node.
class Node:
    def __init__(self, val = 0, neighbors = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        h={}
        if node is None:
            return None
        def dfs(n):
            if n in h:
                return h[n]
            c=Node(n.val)
            h[n]=c
            for ne in n.neighbors:
                c.neighbors.append(dfs(ne))
            return c
        return dfs(node)