"""
# Definition for a Node.
class Node:
    def __init__(self, val: int = 0, neighbors: Optional[List['Node']] = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        # Create Dictionary where key is original graph node and value is copied graph node
        mapping = {}
        if not node:
            return
        def helper(cur):
            if cur in mapping:
                return mapping[cur]
            mapping[cur] = Node(cur.val)
            for nei in cur.neighbors:
                mapping[cur].neighbors.append(helper(nei))
            return mapping[cur]
        helper(node)
        return mapping[node]

