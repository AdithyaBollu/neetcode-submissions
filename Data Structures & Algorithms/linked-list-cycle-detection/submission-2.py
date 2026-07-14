# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        tortise = head
        hare = head

        while hare is not None and hare.next is not None:
            hare = hare.next.next
            tortise = tortise.next
            if tortise is hare:
                return True
        
        return False