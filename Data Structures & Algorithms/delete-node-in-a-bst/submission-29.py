# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def minNode(self,root):
        cur = root
        while root:
            cur = root
            root = root.left
        return cur

    def deleteNode(self, root: Optional[TreeNode], key: int) -> Optional[TreeNode]:
        #guranteed to exist in the Tree is my assumptoin
        if not root:
            return None
        if root.val > key:
            root.left = self.deleteNode(root.left, key)
        elif root.val < key:
            root.right = self.deleteNode(root.right, key)
        elif root.val == key: #refactor
            if not root.left:
                return root.right
            if not root.right:
                return root.left
            minValueNode = self.minNode(root.right)
            root.val = minValueNode.val
            root.right = self.deleteNode(root.right, minValueNode.val)
        return root

 