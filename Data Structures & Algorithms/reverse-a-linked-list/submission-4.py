# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        # none -> 0 -> 1 -> 2 -> 3
        # previous -> current (head) -> next_node

        previous = None
        current = head

        while current:
            # none -> 0 -> 1 -> 2 -> 3
            # previous -> current (head) -> next_node
            next_node = current.next # 1
            current.next = previous # 0 <- 1
            previous = current # move previous to 0
            current = next_node # move current to 1

        return previous
