# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        # Case 0: Empty List
        if not head:
            return None

        # Case 1: Head-only List
        n1 = head
        if not n1.next: 
            return head

        # Case 2: Two Nodes only
        n2 = head.next
        n1.next = None
        if not n2.next:
            n2.next = n1
            return n2

        # Case 3: >=3 nodes
        n3 = n2.next
        while n3.next:
            n2.next = n1
            n1, n2, n3 = n2, n3, n3.next
        
        n2.next = n1
        n3.next = n2
        return n3