# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        start = head
        end = head
        end_list = []
        while end.next != None:
            end = end.next
            end_list.append(end)
        if end_list:
            end = end_list.pop()
        i = 2
        while start != end:
            if i % 2 == 0:
                temp = start.next
                start.next = end
                start = temp
            elif i % 2 == 1:
                end.next = start
                end = end_list.pop()
            
            i += 1
        end.next = None
       