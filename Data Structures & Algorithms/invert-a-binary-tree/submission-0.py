# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def invertTree(self, root: Optional[TreeNode]) -> Optional[TreeNode]:

        # Given a tree each nodes has a kid, so you want to switch the two kids until you reach the end 

        # 0-100, values: -100 to 100, duplicates

        # [] == return null, [1,2,3] = 1,3,2 , [2] = 2

        # swap left and right and then call itself on the right and then call itself on the left  if left and right are empty STOP

        if root == None:
            return None

        root.left, root.right = root.right, root.left

        self.invertTree(root.left)
        self.invertTree(root.right)
            
        return root


        