class MinStack:
    def __init__(self):
        # init stack and minStack 
        self.stack = []
        self.minStack = []

    def push(self, val: int) -> None:
        # append min element to minStack 
        # Track each value that is a new minimum, including duplicates.
        if not self.minStack or val <= self.minStack[-1]:
            self.minStack.append(val)
        
        # append value onto stack anyways 
        self.stack.append(val)

    def pop(self) -> None:
        # return or raise valueError 
        if (not self.stack and not self.minStack):
            raise ValueError("Error: stack is empty!")
        
        # if popped element happens to be min value
        # remove that value off of minStack 
        if (self.stack[-1] == self.minStack[-1]):
            self.minStack.pop()
        
        self.stack.pop() 

    def top(self) -> int:
        # check for empty stack
        if (not self.stack):
            raise ValueError("Error: stack is empty!")
        
        return self.stack[-1] 

    def getMin(self) -> int:
        # get min value from stack
        if (not self.minStack):
            raise ValueError("Error: stack is empty!")
        
        return self.minStack[-1] 
         
if __name__ == "__main__":
    minStack = MinStack()
    minStack.push(-1)
    minStack.push(5)
    minStack.push(0)
    minStack.push(-5)
    print(minStack.getMin())
    minStack.pop()
    print(minStack.getMin())
    minStack.pop()
    print(minStack.getMin())
    minStack.pop()
    print(minStack.getMin())
    minStack.pop()
    minStack.push(4)
    minStack.push(-4)
    minStack.push(2)
    print(minStack.getMin())
    minStack.pop()
    print(minStack.getMin())
    minStack.pop()
    print(minStack.getMin())