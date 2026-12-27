# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxDepth(self, root: Optional[TreeNode]) -> int:
        # Return longest count of nodes until we hit no kids

        # values don't matter, 0 - 10,000

        # [] = return 0, [1] = count = 1, [1,2,3,4,5,6,7,8] count = 4

        # recursive call, call for left call for right take the bigger one and add it to count. 
        if root == None:
            return 0
            
        left_ans =  self.maxDepth(root.left)
        right_ans =  self.maxDepth(root.right)

        max_val = max(left_ans, right_ans)

        return max_val + 1