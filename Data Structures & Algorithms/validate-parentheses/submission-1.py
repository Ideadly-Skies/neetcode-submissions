class Solution:
    def isValid(self, s: str) -> bool:
        # declare parentheses_dict and stack
        parentheses_dict = {')': '(', '}': '{', ']': '['}
        stack = []
        
        # iterate through the string  
        for char in s:
            # closing bracket
            if char in parentheses_dict:
                # stack already empty  
                if not stack:
                    return False 
                
                # top of the stack does not match curr closing bracket pair
                elif (stack and stack[-1] != parentheses_dict[char]):
                    return False 
                
                # top of stack matches the curr closing bracket pair
                elif (stack and stack[-1] == parentheses_dict[char]):
                    # pop from the stack
                    stack.pop()
                     
            # opening bracket
            else:
                # push to the stack
                stack.append(char) 
        
        # return whether stack is empty
        return stack == []
    
s1 = Solution()
print(s1.isValid("[]"))
print(s1.isValid("([{}])"))
print(s1.isValid("[(])"))
print(s1.isValid("(])"))