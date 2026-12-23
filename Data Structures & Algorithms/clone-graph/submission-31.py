"""
# Definition for a Node.
class Node:
    def __init__(self, val: int = 0, neighbors: Optional[List['Node']] = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        if not node:
            return
        mapping = {}
        # Start Iteration where cur represents original graph node
        cur = node 
        visit = set()
        def helper(cur: Optional['Node']):
            visit.add(cur)
            if cur not in mapping:
                mapping[cur] = Node(cur.val)
            for nei in cur.neighbors:
                if nei not in mapping:
                    mapping[nei] = Node(nei.val)
                mapping[cur].neighbors.append(mapping[nei])
                if nei not in visit:
                    helper(nei)
        helper(cur)
        return mapping[node]

