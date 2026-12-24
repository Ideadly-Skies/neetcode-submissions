class Solution:
    def isValid(self, s: str) -> bool:
        # init dict and stack variable 
        p_dict = {']': '[', '}': '{', ')': '('} 
        stack = [] 
            
        # iterate through each parenthesis 
        for p in s:
            # append closing parenthesis
            if p in ['[', '(', '{']:
                stack.append(p)
            # opening parenthesis 
            else:
                # not valid parenthesis
                if (stack == [] or stack[-1] != p_dict[p]):
                    return False
                # pop opening parenthesis
                stack.pop()
                
        # return true if stack is empty
        return stack == [] 
    
s1 = Solution()
print(s1.isValid("[]"))