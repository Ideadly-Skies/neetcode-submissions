class Node:
    # constructor for node instance
    def __init__(self, val, prev=None, next=None):
        self.val = val
        self.prev = prev
        self.next = next

# doubly linked-list implementation
class BrowserHistory:
    # ---- constructor ----
    def __init__(self, homepage: str):
        # init curr url to homepage
        self.curr = Node(homepage)

    # ---- visit ----
    def visit(self, url: str):
        # init new url node instance
        new_url= Node(url, self.curr)
        
        # clear forward history of curr
        self.curr.next = new_url
        self.curr = self.curr.next
    
    # ---- back ----
    def back(self, steps: int):
        # go back while curr is valid and steps > 0
        while (self.curr.prev and steps > 0):
            # step back one node
            self.curr = self.curr.prev    
            
            # decrement steps
            steps -= 1
        
        # return current url
        return self.curr.val 
        
    # ---- forward ----
    def forward(self, steps: int):
        # go forward while curr is valid and steps > 0
        while (self.curr.next and steps > 0):
            # step forward one node
            self.curr = self.curr.next    
            
            # decrement steps
            steps -= 1
        
        # return current url
        return self.curr.val

if __name__ == "__main__":
    browserHistory = BrowserHistory("neetcode.com")
    browserHistory.visit("google.com");
    browserHistory.visit("facebook.com");
    browserHistory.visit("youtube.com");
    print(browserHistory.back(1));
    print(browserHistory.back(1));
    print(browserHistory.forward(1));
    browserHistory.visit("linkedin.com");
    print(browserHistory.forward(2));
    print(browserHistory.back(2));
    print(browserHistory.back(7));