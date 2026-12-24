class Node:
    # constructor for node instance
    def __init__(self, val, prev=None, next=None):
        self.val = val
        self.prev = prev
        self.next = next

class BrowserHistory:
    # constructor for BrowserHistory 
    def __init__(self, homepage: str):
        self.curr = Node(homepage)
        
    def visit(self, url: str) -> None:
        # set next pointer of curr to new node
        self.curr.next = Node(url, self.curr)
        self.curr = self.curr.next
        
    def back(self, steps: int) -> str:
        # while we could still traverse backwards
        while self.curr.prev and steps > 0:
            # set curr to prev node
            self.curr = self.curr.prev 
            steps -= 1
        
        # return self.curr.val    
        return self.curr.val
            
    def forward(self, steps: int) -> str:
        # while we could still traverse forward
        while self.curr.next and steps > 0:
            # set curr to next node
            self.curr = self.curr.next
            steps -= 1
            
        # return self.curr.val
        return self.curr.val
    
    def traverse(self):
        # traverse all the way to the end
        # of the list 
        curr = self.curr
        while curr.next is not None:
            print(f"{curr.val} ", end=" ")
            curr = curr.next 
        print(curr.val)
    
if __name__ == "__main__":
    browserHistory = BrowserHistory("neetcode.com")
    browserHistory.visit("google.com");
    browserHistory.visit("facebook.com");
    browserHistory.visit("youtube.com");
    browserHistory.back(1);
    browserHistory.back(1);
    browserHistory.forward(1);
    browserHistory.visit("linkedin.com");
    browserHistory.forward(2);
    browserHistory.back(2);
    browserHistory.back(7);
    browserHistory.traverse();