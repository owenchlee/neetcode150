# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverse(self, head: Optional[ListNode]) -> Optional[ListNode]:
        l = None
        r = head
        while r != None:
            rnext = r.next
            r.next = l
            l = r
            r = rnext
        return l
        
    def reorderList(self, head: Optional[ListNode]) -> None:
        if not head.next:    
            return   
        #find middle and split
        slow = head
        fast = head
        while fast and fast.next:
            prev = slow
            fast = fast.next.next
            slow = slow.next
        prev.next = None
        second = self.reverse(slow)
        #reverse the second half
        #alternate taking the unsorted and sorted nodes

        counter = 0
        res = head
        while second and head:
            if counter % 2 == 0:
                headnext = head.next
                head.next = second
                if not headnext:      # rest of second is already attached
                    break
                second = second.next
                head = head.next
            else:
                head.next = headnext
                head = head.next
            counter += 1
        
        


    
        