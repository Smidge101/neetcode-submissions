# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        current = head
        previous = None

        while current:
            next_node = current.next
            current.next = previous
            previous = current
            current = next_node

        new_head = previous

        if n == 1:
            previous = previous.next

        else:
            for i in range (n-2):
                new_head = new_head.next
            new_head.next = new_head.next.next

        current = previous
        previous = None

        while current:
            next_node = current.next
            current.next = previous
            previous = current
            current = next_node

        return previous
        
        