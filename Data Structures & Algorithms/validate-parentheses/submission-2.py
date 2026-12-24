class Solution:
    def isValid(self, s: str) -> bool:
        # declare parentheses_dict and stack
        parentheses_dict = {')': '(', '}': '{', ']': '['}
        stack = []
        
        # iterate through the string  
        for char in s:
            # closing bracket
            if char in parentheses_dict:
                # stack not empty and top of stack matches opening
                # bracket pair 
                if (stack and stack[-1] == parentheses_dict[char]):
                    stack.pop() 
                else:
                    return False 
                     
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