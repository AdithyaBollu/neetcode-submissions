# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        new = None


        head_1 = list1
        head_2 = list2
        if head_1 and not head_2:
            return head_1
        if head_2 and not head_1:
            return head_2
        if head_1 and head_2:
            if head_1.val < head_2.val:
                new = ListNode(head_1.val, None)
                head_1 = head_1.next
            else:
                new = ListNode(head_2.val, None)
                head_2 = head_2.next
        
        temp = new
        while head_1 != None and head_2 != None:
            
            print(head_1.val, head_2.val)
            if head_1.val < head_2.val:
                temp.next = ListNode(head_1.val, None)
                head_1 = head_1.next
            else:
                temp.next = ListNode(head_2.val, None)
                head_2 = head_2.next
            temp = temp.next
        
        while head_1 != None:
            temp.next = ListNode(head_1.val, None)
            temp = temp.next
            head_1 = head_1.next
        
        while head_2 != None:
            temp.next = ListNode(head_2.val, None)
            temp = temp.next
            head_2 = head_2.next

        return new