"""
19. Remove Nth Node From End of List

Given the head of a linked list, remove the nth node from the end of the list and return its head.

 

Example 1:

Input: head = [1,2,3,4,5], n = 2
Output: [1,2,3,5]
Example 2:

Input: head = [1], n = 1
Output: []
Example 3:

Input: head = [1,2], n = 1
Output: [1]
 

Constraints:

The number of nodes in the list is sz.
1 <= sz <= 30
0 <= Node.val <= 100
1 <= n <= sz

"""

# Definition for singly-linked list.
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

class Solution:
    def removeNthFromEnd(self, head: ListNode | None, n: int) -> ListNode | None:
        dummy = ListNode()
        dummy_head = dummy
        curr = dummy
        dummy.next = head

        for i in range(n):
            dummy = dummy.next
        
        while dummy.next is not None:
            dummy = dummy.next
            curr = curr.next
        
        deleted_node = curr.next
        curr.next = deleted_node.next if deleted_node.next else None
        deleted_node = None
        return dummy_head.next
