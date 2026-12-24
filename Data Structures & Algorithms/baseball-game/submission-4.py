from typing import List

class Solution:
    def calPoints(self, operations: List[str]) -> int:
        # operand stack to store operands 
        operand_stack = []  
        
        for operation in operations:
            try:
                # (1) operation is a number
                operation = float(operation)
                operand_stack.append(int(operation))
            except ValueError: 
                # (2) operation is '+' operand – addition
                if operation == '+':
                    op1, op2 = operand_stack[-2], operand_stack[-1]

                    # add two operands together 
                    operand_stack.append(op1 + op2)
                    
                # (3) operation is 'D' operand – double
                elif operation == 'D':
                    operand_stack.append(operand_stack[-1] * 2)
                
                # (4) operation is 'C' operand – invalidate 
                else:
                    # remove top-most operand 
                    operand_stack.pop()
                
        # return sum of operand
        return sum(operand_stack)

s1 = Solution()
print(s1.calPoints(["5","-2","4","C","D","9","+","+"]))