from typing import List

class Solution:
    def calPoints(self, operations: List[str]) -> int:
        # representing stack 
        record = []
        
        # iterate through each entry in operations 
        i = 0  
        while i < len(operations):
            # current operation
            operation = operations[i]
             
            # (0) case for positive operand: push to record
            if operation.isnumeric():
                record.append(int(operation))
                
            # (2) case for negative operand
            elif operation[0] == '-': 
                record.append(-1 * int(operation[1:]))
                
            # (1) case for '+': add previous two numbers
            elif operation == '+':
                # sum both nums and append
                record.append(record[-1] + record[-2])
            
            # (2) case for 'D': double previous number
            elif operation.lower() == 'd':
                print(record) 
                
                # double the num and append
                record.append(record[-1] * 2)

            # (3) invalidate and remove the previous score
            else:
                # check for empty stack
                if not record:
                    raise ValueError("Cannot pop from an empty stack!")
                
                # pop last element from record
                record.pop()
            
            # increment `i`
            i += 1
        
        # return sum of record
        return sum(record)
    
if __name__ == "__main__":
    s1 = Solution()
    # print(s1.calPoints(["1","2","+","C","5","D"]))
    # print(s1.calPoints(["5","D","+","C"]))
    # print(s1.calPoints(["5","2","C","D","+"]))
    print(s1.calPoints(["5","-2","4","C","D","9","+","+"]))