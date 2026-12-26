from typing import Optional
import copy

class ListNode:
    # constructor of ListNode class
    def __init__(self, val=None, next=None):
        self.val = val
        self.next = next 

class Solution:
    # merge two sorted lists together
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        # instantiate curr and dummy node
        self.curr = self.dummy = ListNode()
        
        # while we could still iterate through both list 
        while list1 and list2:
            # list1 val is lte to list2 val 
            if list1.val <= list2.val:
                # set dummy node to point to list1
                self.dummy.next = list1
                self.dummy = self.dummy.next
                
                # increment list1 pointer
                list1 = list1.next
                
            else:
                # set dummy node to point to list2
                self.dummy.next = list2
                self.dummy = self.dummy.next
                
                # increment list 2 pointer
                list2 = list2.next
                
        # ---- clean up leftover pointers ----
        # clean up list1 
        while list1:
            # set dummy node to point to list1            
            self.dummy.next = list1
            self.dummy = self.dummy.next

            # increment list1 ptr
            list1 = list1.next
        
        # clean up list2 
        while list2:
            # set dummy node to point to list2
            self.dummy.next = list2
            self.dummy = self.dummy.next

            # increment list1 ptr
            list2 = list2.next 
                
        # ---- return curr pointer ---- 
        return self.curr.next
    
if __name__ == "__main__":
    # init nodes and their connection
    node3 = ListNode(4)
    node2 = ListNode(2, node3)
    node1 = ListNode(1, node2)

    node6 = ListNode(5)
    node5 = ListNode(3, node6)
    node4 = ListNode(1, node5) 
     
    # invoke s1 and print 
    s1 = Solution()
    curr = s1.mergeTwoLists([], [])