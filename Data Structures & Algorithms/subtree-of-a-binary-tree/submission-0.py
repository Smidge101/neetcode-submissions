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
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
        # Return true if the whole subroot appears in the tree every root too

        # Values and shape max, bg: 1-2000 and sm: 1:1000 and neither are empty

        # bg [1,2,3], sm [2] = return True,   Bg [1] sm [1,2,3] return False, Bg [1,2,3] sm [1,2,3] return False Bg [1,2,3] sm [4,5,6] = return False
 
        # recursie call te left side of the bg tree and we wnt to rrecurvisely call the right of tree, if left subtree or right subtree == True return true else, return False
        if not root:
            return False
        if self.isSameTree(root, subRoot):
            return True

        if self.isSubtree(root.left, subRoot) or self.isSubtree(root.right, subRoot):
            return True

        return False
    
        


        