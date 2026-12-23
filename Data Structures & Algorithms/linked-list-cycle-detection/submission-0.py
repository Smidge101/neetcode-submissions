# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        current_head = head
        hash_map = {}

        while current_head and current_head not in hash_map:
            hash_map[current_head] = current_head.next
            current_head = current_head.next

        if current_head in hash_map:
            return True

        return False

        