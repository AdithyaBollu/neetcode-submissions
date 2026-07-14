# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        
        new_head = None
        stack = []

        node = head
        while node != None:
            stack.append(node.val)
            node = node.next

        if stack:
            new_head = ListNode(stack.pop(), None)
            temp = new_head
            while stack:
                temp.next = ListNode(stack.pop(), None)
                temp = temp.next
        

        return new_head
            
