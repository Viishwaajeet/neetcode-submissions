# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        list_len=0
        temp=head
        while(temp):
            list_len+=1
            temp=temp.next
        
        node_to_remove=list_len-n
        i=0
        temp=head
        while(temp):
            if(node_to_remove==0):
                head=head.next
                return head
            if(i+1==node_to_remove):
                temp.next=temp.next.next
                return head
            temp=temp.next
            i+=1


