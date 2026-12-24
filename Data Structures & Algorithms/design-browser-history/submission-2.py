# ---- doubly linkedList node ---- 
class Node:
    # ---- Node constructor ----
    def __init__(self, val: int, prev=None, next=None):
        self.val = val
        self.prev = prev
        self.next = next

# ---- BrowserHistory class ---- 
class BrowserHistory:

    # ---- constructor of BrowserHistory ----
    def __init__(self, homepage: str):
        # setup new curr with homepage as value
        self.curr = Node(homepage)

    # ---- visit url and clear forward history ----
    def visit(self, url: str) -> None:
        # set curr.next to point to the next node which points to curr
        self.curr.next = Node(url, self.curr)
        
        # remove the history after curr 
        self.curr = self.curr.next 

    # ---- go back n steps to previous page ----
    def back(self, steps: int) -> str:
        # keep traversing backward n steps 
        while (self.curr.prev and steps > 0):
            # keep moving current pointer backward
            self.curr = self.curr.prev 
            
            # decrement steps
            steps -= 1  
        
        # return val of current pointer
        return self.curr.val

    # ---- go forward n steps to next page ----
    def forward(self, steps: int) -> str:
        # keep traversing forward n-steps 
        while (self.curr.next and steps > 0):
            # keep moving current pointer forward 
            self.curr = self.curr.next
            
            # decrement steps
            steps -= 1
            
        # return val of current pointer
        return self.curr.val 

if __name__ == "__main__":
    # Your BrowserHistory object will be instantiated and called as such:
    browserHistory = BrowserHistory("neetcode.com")
    browserHistory.visit("google.com")
    browserHistory.visit("facebook.com")
    browserHistory.visit("youtube.com")
    
    # the linkedList now
    # ["neetcode.com"] -> ["google.com"] -> ["facebook.com"] -> ["youtube.com"]
       
    # go back several places in history
    print(browserHistory.back(1))    # will output facebook
    print(browserHistory.back(1))    # will output google
    print(browserHistory.forward(1)) # will output facebook
    
    # visit linkedin
    browserHistory.visit("linkedin.com") # will set linkedIn after facebook 
    # ["neetcode.com"] -> ["google.com"] -> ["facebook.com"] -> ["linkedIn.com"]
    
    # invoke some more operation
    print(browserHistory.forward(2))
    print(browserHistory.back(2))
    print(browserHistory.back(7))