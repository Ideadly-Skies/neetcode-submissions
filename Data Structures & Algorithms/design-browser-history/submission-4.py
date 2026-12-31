# ---- node for doubly linked-list ----
class Node:
    # ---- constructor for doubly linkedList ----
    def __init__(self, val: int, prev=None, next=None):
        # init val with val 
        self.val = val
        
        # init next and prev ptr
        self.prev = prev 
        self.next = next

class BrowserHistory:
    # ---- constructor for BrowserHistory class ----
    def __init__(self, homepage: str):
        # init curr url with homepage str
        self.curr = Node(homepage)       

    def visit(self, url: str) -> None:
        # init new url node pointing prev at curr
        new_url = Node(url, self.curr)
        
        # point curr to new_url
        self.curr.next = new_url
        
        # set curr to new_url clearing forward history
        self.curr = new_url   
        
    def back(self, steps: int) -> str:
        # go back n steps
        while (self.curr.prev and steps > 0):
            # go back to prev pointer
            self.curr = self.curr.prev
            
            # decrement steps
            steps -= 1
        
        # return current url val
        return self.curr.val   

    def forward(self, steps: int) -> str:
        # go forward n steps
        while (self.curr.next and steps > 0):
            # go to the next pointer
            self.curr = self.curr.next
            
            # decrement steps
            steps -= 1
            
        # return current url val  
        return self.curr.val

# Your BrowserHistory object will be instantiated and called as such:
# obj = BrowserHistory(homepage)
# obj.visit(url)
# param_2 = obj.back(steps)
# param_3 = obj.forward(steps)

if __name__ == "__main__":
    # ---- init browserHistory ----
    browserHistory = BrowserHistory("neetcode.com") 
    browserHistory.visit("google.com");       # You are in "neetcode.com". Visit "google.com"
    browserHistory.visit("facebook.com");     # You are in "google.com". Visit "facebook.com"
    browserHistory.visit("youtube.com");      # You are in "facebook.com". Visit "youtube.com"
    print(browserHistory.back(1));             # You are in "youtube.com", move back to "facebook.com" return "facebook.com"
    browserHistory.back(1);                   # You are in "facebook.com", move back to "google.com" return "google.com"
    browserHistory.forward(1);                # You are in "google.com", move forward to "facebook.com" return "facebook.com"
    browserHistory.visit("linkedin.com");     # You are in "facebook.com". Visit "linkedin.com"
    browserHistory.forward(2);                # You are in "linkedin.com", you cannot move forward any steps.
    browserHistory.back(2);                   # You are in "linkedin.com", move back two steps to "facebook.com" then to "google.com". return "google.com"
    print(browserHistory.back(7));            # You are in "google.com", you can move back only one step to "neetcode.com". return "neetcode.com" 