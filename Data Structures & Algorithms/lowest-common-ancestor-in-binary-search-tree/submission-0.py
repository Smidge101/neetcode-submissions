# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def lowestCommonAncestor(self, root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:
        current = root
        max_val, min_val = max(p.val,q.val), min(p.val,q.val)

        while current:
            if current.val < min_val:
                current = current.right
            elif current.val > max_val:
                current = current.left
            else:
                return current


        