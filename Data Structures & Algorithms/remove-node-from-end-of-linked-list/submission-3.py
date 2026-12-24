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

    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        if not head.next:
            return None
        #reverse
        #use counter and remove one node
        #reverse again
        start = head #save this
        head = self.reverse(head)
        seek = head
        if n == 1:
            val = head.next
            head = None
            val = self.reverse(val)
            return val
        for i in range(abs(n-2)):
            seek = seek.next
        seek.next = seek.next.next
        head = self.reverse(head)
        return head
            


        