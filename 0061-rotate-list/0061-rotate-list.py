# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def rotateRight(self, head: ListNode | None, k: int) -> ListNode | None:
        if not head or not head.next:
            return head
        n=1
        r=head
        l=head
        while r.next is not None:
            r=r.next
            n+=1
        k=k%n
        if k==0:
            return head
        for i in range(n-k-1):
            l=l.next
        new_head=l.next
        r.next=head
        l.next=None
        return new_head        