from typing import Optional

# Definition for singly-linked list.
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode], prev=None) -> Optional[ListNode]:
        """
        reverse order of linked list using pointer 
        """
        # we return prev
        if not head:
            return prev 
        
        # store original head.next connection 
        temp = head.next

        # point head to prev node
        head.next = prev
        
        # increment prev pointer to head
        prev = head 
        
        # set head to point to temp
        head = temp
        
        # invoke recursive function call
        return self.reverseList(head, prev) 

# ensure certain code only runs when the
# file is executed directly
if __name__ == "__main__":
    n5 = ListNode(5)
    n4 = ListNode(4, n5)
    n3 = ListNode(3, n4)
    n2 = ListNode(2, n3)
    n1 = ListNode(1, n2)

    s1 = Solution()
    curr = s1.reverseList(n1)
    # print curr.next
    while curr.next is not None:
        print(f"{curr.val} -> ", end='')
        curr = curr.next 
        
    # print last node
    print(curr.val)