from typing import Optional

class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next
        
class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        # init pointer 
        prev, curr = None, head 
        
        while curr is not None:
            # set temp to point to `curr.next`
            temp = curr.next
            
            # set curr.next to point to prev
            curr.next = prev 

            # set prev to curr
            prev = curr
            
            # set curr to temp
            curr = temp 
            
        # return the prev pointer
        return prev