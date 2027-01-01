# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        dummy=ListNode()
        dummy.next=head

        temp=dummy
        for _ in range(n):
            temp=temp.next
        
        r,l=temp,dummy
        while(r):
            r=r.next
            if(not r):
                l.next=l.next.next
                head=dummy.next
                return head
            l=l.next
            