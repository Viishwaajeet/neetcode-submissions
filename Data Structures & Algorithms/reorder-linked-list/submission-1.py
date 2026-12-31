# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        slow,fast=head,head.next
        while(fast and fast.next):
            slow=slow.next
            fast=fast.next.next
        
        second=slow.next
        # while(second):
        #     print(second.val,end=" ")
        #     second=second.next
        prev=slow.next=None
        while(second):
            temp=second.next
            second.next=prev
            prev=second
            second=temp

        
        start=head
        # while(start):
        #     print(start.val,end=" ")
        #     start=start.next
        while(prev):
            temp=start.next
            start.next=prev
            prev=prev.next
            start=start.next
            start.next=temp
            start=start.next


        