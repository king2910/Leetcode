# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def removeNthFromEnd(self, head: ListNode | None, n: int) -> ListNode | None:
        l=head
        r=head
        for i in range(n):
            r=r.next
        if r is None:
            return head.next
        while r.next is not None:
            r=r.next
            l=l.next
        l.next=l.next.next
        return head