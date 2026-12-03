# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        # 0, 1, 2, 3, 4, None
        #       l         r   (distance = n+1)
        dummy = ListNode(0, head)
        left = right = dummy

        # move right pointer to build n+1 distance
        while n >= 0 and right:
            right = right.next
            n -= 1

        # shift together until right is None
        while right:
            left = left.next
            right = right.next

        # remove n th node and connect linked list
        left.next = left.next.next

        return dummy.next