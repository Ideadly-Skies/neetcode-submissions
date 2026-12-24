class Node:
    # ---- Node constructor ----
    def __init__(self, val, prev=None, next=None):
        """
        initialize doubly linked-list node with val, prev, and next
        pointer. There are three variable to keep track off when
        constructing a doubly linked-list node 
        """
        self.val = val
        self.prev = prev
        self.next = next
    
class BrowserHistory:
    # ---- BrowserHistory constructor ----
    def __init__(self, homepage: str):
        # the page that we are on now
        self.curr = Node(homepage)
    
    # ---- visit the old url ---- 
    def visit(self, url: str) -> None:
        # link new page after curr 
        self.curr.next = Node(url, prev=self.curr) 
        
        # replacing the old forward history
        self.curr = self.curr.next
    
    # ---- following prev ----     
    def back(self, steps: int) -> str:
        # stop at homepage
        while self.curr.prev and steps > 0:
            self.curr = self.curr.prev
            steps -= 1
        
        # return current value
        return self.curr.val
    
    # ---- stop at the newest page ----
    def forward(self, steps: int) -> int:
        while self.curr.next and steps > 0:
            self.curr = self.curr.next
            steps -= 1
        
        # return current value
        return self.curr.val
    
if __name__ == "__main__":
    # ----- initialization phase ------
    # init browserHistory with "neetcode.com" as URL
    browserHistory = BrowserHistory("neetcode.com")
    browserHistory.visit("google.com")
    browserHistory.visit("facebook.com")
    browserHistory.visit("youtube.com")
    
    # the linkedList now
    # ["neetcode.com"] -> ["google.com"] -> ["facebook.com"] -> ["youtube.com"]
       
    # go back several places in history
    print(browserHistory.back(1))
    print(browserHistory.back(1))
    print(browserHistory.forward(1))
    
    # visit linkedin
    browserHistory.visit("linkedin.com")
    
    # invoke some more operation
    print(browserHistory.forward(2))
    print(browserHistory.back(2))
    print(browserHistory.back(7))