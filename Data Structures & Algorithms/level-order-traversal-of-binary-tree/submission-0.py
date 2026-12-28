# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        if root == None:
            return []

        final_list = []
        queue = deque([root])

        while queue:
            list_while = []
            for i in range(len(queue)):
                current = queue.popleft()
                list_while.append(current.val)
                if current.left: queue.append(current.left)
                if current.right: queue.append(current.right)
            final_list.append(list_while)

        return final_list

