from typing import Optional

# Definition for singly-linked list.
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next
        
class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        # create ListNode instance 
        start = tail = ListNode()
        
        # update both pointers 
        while list1 and list2:
            # update tail to point to l1 
            if list1.val < list2.val:
                tail.next = list1
                list1 = list1.next
            # update tail to point to l2
            else:
                tail.next = list2
                list2 = list2.next
                
            # update tail pointer
            tail = tail.next
        
        # set tail.next to list1 
        if list1:
            tail.next = list1
        
        # set tail.next to list2 
        elif list2:
            tail.next = list2
        
        # return start of linkedlist 
        return start.next