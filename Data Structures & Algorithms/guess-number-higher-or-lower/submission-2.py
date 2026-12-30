# The guess API is already defined for you.
# @param num, your guess
# @return -1 if num is higher than the picked number
#          1 if num is lower than the picked number
#          otherwise return 0
# def guess(num: int) -> int:

class Solution:
    def guessNumber(self, n: int) -> int:
        # init left and right pointers 
        left = 1
        right = n
        
        # iterate while left is still less than right
        while True:
            # compute pick
            pick = (left + right) // 2 
            
            # compute res
            res = guess(pick)  
             
            # ---- narrowing search space ---- 
            # guess is too low
            if (res > 0):
                # update left pointer
                left = pick + 1
                
            # guess is too high
            elif (res < 0):
               # update right pointer
                right = pick - 1 
                
            # target found
            else:
                return pick