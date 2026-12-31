# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        arr=[]
        while(head):
            arr.append(head)
            head=head.next        
        dummy=ListNode()
        res=dummy
        l,r=0,len(arr)-1
        while(l<=r):
            if(l==r):
                dummy.next=arr[l]
                dummy=dummy.next
                break
            dummy.next=arr[l]
            dummy=dummy.next
            dummy.next=arr[r]
            dummy=dummy.next
            l,r=l+1,r-1
        
        dummy.next=None
        head=res.next