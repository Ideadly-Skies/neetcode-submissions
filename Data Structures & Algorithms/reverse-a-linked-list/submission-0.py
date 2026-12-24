# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        """
        reverse order of linked list using pointer 
        """
        # initialize pointers 
        back, front = None, head
        
        # iterate while front pointer is valid
        while front:
            # store to temp pointer
            temp = front.next

            # point front.next ptr to back
            front.next = back
            
            # update back ptr to front
            back = front
            
            # update front to temp
            front = temp
        
        # return reverse order of linked list 
        return back