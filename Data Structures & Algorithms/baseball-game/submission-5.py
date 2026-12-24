from typing import List

class Solution:
    def is_number(self, s: str):
        # input is a real number 
        try:
            float(s)
            return True
        # input is not a number
        except ValueError:
            return False 

    
    def calPoints(self, operations: List[str]) -> int:
        # stack to store int numbers
        stack = []
        
        # iterate through each operation 
        for operation in operations:
            print(stack) 
            
            # operation is a number 
            if (self.is_number(operation)):
                # append to stack
                stack.append(int(operation))
            
            # add sum of two previous score    
            elif operation == '+':
                # sum two previous score
                if len(stack) >= 2:
                    stack.append(stack[-1] + stack[-2])
                 
            # record double previous score
            elif operation.lower() == 'd':
                # check if stack is empty 
                if stack: 
                    # append double previous score
                    stack.append(stack[-1] * 2)
            
            # invalidate record and remove from stack 
            elif operation.lower() == 'c':
                # remove from stack 
                if stack: 
                    stack.pop()
                    
        # return the last element
        return sum(stack) 
    
s1 = Solution()
print(s1.calPoints(["1","2","+","C","5","D"]))