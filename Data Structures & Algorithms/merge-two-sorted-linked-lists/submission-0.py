# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        dummy = ListNode()
        curr = dummy

        while list1 and list2:
            # link the smaller node to curr.next
            # advance the list you took it from
            # advance curr
            if list1.val < list2.val:
                curr.next = list1
                temp = list1.next
                list1.next = None
                list1 = temp
            else:
                curr.next = list2
                temp = list2.next
                list2.next = None
                list2 = temp
            curr = curr.next
            
        # attach the leftover list (one line)
        if list1:
            curr.next = list1
        
        if list2:
            curr.next = list2

        return dummy.next
       
        