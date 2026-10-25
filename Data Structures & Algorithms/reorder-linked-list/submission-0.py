# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        curr = head
        while curr and curr.next and curr.next.next:
            prev = curr
            tail = None
            while prev.next.next:
                prev = prev.next
            tail = prev.next
            prev.next = None
            tail.next = curr.next 
            curr.next = tail
            curr = tail.next

