# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
        # Given the root of two trees if the whole trees are equal and false otherwise

        # Values matter and shape matter, duplicates can happen, 0-100 nodes

        # tree1 [] tree [1] = false, tree1 [123] tree 2 [1,2,3] ==  false, t1 [1,2,3] t2 [4,5,6] return

        # If t1 and or t2 is None then return False, if values t1 and t2 are equal if not return False, 

        # We need to call the function: tree1 left is not equal to tree2 left return and then if tree1 right == tree2 right return False, return true 
        if not p and not q:
            return True 

        if not p or not q:
            return False

        if p.val != q.val:
            return False

        if not self.isSameTree(p.left, q.left):
            return False
        if not self.isSameTree(p.right, q.right):
            return False

        return True
        