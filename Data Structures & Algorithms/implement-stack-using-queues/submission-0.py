from collections import deque

class MyStack:

    def __init__(self):
        # init queue 
        self.queue = deque()
        
        # init length var 
        self.length = 0

    def push(self, x: int) -> None:
        # left signifying start of queue
        self.queue.appendleft(x)
        self.length += 1
          
    def pop(self) -> int:
        # pop from "top" of stack
        if self.length > 0:
            elem = self.queue.popleft()
            self.length -= 1

            return elem
        
    def top(self) -> int:
        # peek from left of queue
        if self.length > 0:
            return self.queue[0] 

    def empty(self) -> bool:
        # check if queue is empty
        return self.length == 0 

# Your MyStack object will be instantiated and called as such:
# obj = MyStack()
# obj.push(x)
# param_2 = obj.pop()
# param_3 = obj.top()
# param_4 = obj.empty()