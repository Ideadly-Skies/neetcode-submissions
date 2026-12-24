class Node:
    def __init__(self, val):
        self.val = val
        self.next = None
        self.prev = None

class MyLinkedList:
    
    # ---- constructor ---- 
    def __init__(self):
        self.head = None
        self.tail = None
        self.length = 0

    # ---- obtain node at index ----
    def get(self, index: int) -> int:
        if index < 0 or index >= self.length:
            return -1 

        # obtain node at head 
        curr = self.head 
        
        # iterate until element before index 
        for _ in range(index):
            curr = curr.next 

        # return current value of node
        return curr.val

    # ---- add node at head ----
    def addAtHead(self, val: int) -> None:
        # instantiate new node 
        new_node = Node(val) 
        
        # head non-existent
        if not self.head:
            # set head and tail to new_val 
            self.head = self.tail = new_node
        else:
            # set new connection 
            new_node.next = self.head
            self.head.prev = new_node
            
            # set head to new_node 
            self.head = new_node 
            
        # increment length
        self.length += 1 
        
    # ---- add node at tail ----
    def addAtTail(self, val: int) -> None:
        # instantiate new node
        new_node = Node(val)
        
        # tail non-existent
        if not self.tail:
            # set head and tail to new_val
            self.head = self.tail = new_node
        else:
            # set new connection
            self.tail.next = new_node
            new_node.prev = self.tail
            
            # set tail to new_node 
            self.tail = new_node
        
        # increment length
        self.length += 1 
    
    # ---- add node at index ---- 
    def addAtIndex(self, index: int, val: int) -> None:
        # (1) add at head
        if index == 0:
            self.addAtHead(val)
        # (2) add at tail
        elif index == self.length:
            self.addAtTail(val)
        # (3) add at the middle
        elif index > 0 and index < self.length: 
            # obtain node at head
            curr = self.head
            
            # create new_node
            new_node = Node(val)
            
            # iterate until insertion position 
            for _ in range(1, index):
                curr = curr.next
                
            # configure connection for new node added
            new_node.next = curr.next
            new_node.prev = curr 
            
            # configure next to point to new node 
            curr.next.prev = new_node
            curr.next = new_node
            
            # increment length
            self.length += 1 
    
    # ---- delete node at index ---- 
    def deleteAtIndex(self, index: int) -> None:
        if index < 0 or index >= self.length:
            return 
        
        # (0) remove head
        if (index == 0):
            self.head = self.head.next
            
            # decrement length
            self.length -= 1
        # (1) remove last element   
        elif (index == self.length-1):
            self.tail = self.tail.prev
            self.tail.next = None 
            
            # decrement length
            self.length -= 1
            
        # (2) remove from middle 
        elif (index > 0 and index < self.length-1):
            # obtain node at head
            curr = self.head
            
            # iterate until deletion position
            for _ in range(1, index):
                curr = curr.next
            
            # capture removed node 
            removed_node = curr.next
            
            # set curr.next to point to curr.next.next
            curr.next = curr.next.next
            removed_node.next = removed_node.prev = None
        
            # decrement length
            self.length -= 1
    
    # ---- print current list ---- 
    def printList(self):
        curr = self.head
        
        while curr.next is not None:
            print(f"{curr.val} -> ", end="")
            curr = curr.next 
             
        print(curr.val)