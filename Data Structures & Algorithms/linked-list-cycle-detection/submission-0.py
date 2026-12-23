# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        #track visited nodes in a set
        #return true if the node is visited more than once
        #return false if it ever ends up as null
        seen = set()
        curr = head
        while curr != None:
            if curr in seen:
                return True
            seen.add(curr)
            curr = curr.next
        return False
        