# The guess API is already defined for you.
# @param num, your guess
# @return -1 if num is higher than the picked number
#          1 if num is lower than the picked number
#          otherwise return 0
# def guess(num: int) -> int:
#     # there is no need to define we have a predefined API already
#     pass 

class Solution:
    def guessNumber(self, n: int) -> int:
        # init boundary pointers
        low = 1
        high = n
        
        # iterate between low and high 
        while low <= high:
            # calculate mid pointer
            mid = (low + high) // 2
            
            # our guess is too low
            if (guess(mid) > 0):
                # update low pointer accordingly
                low = mid + 1
                
            # our guess is too high
            elif (guess(mid) < 0):
                # update high pointer accordingly
                high = mid - 1
                
            # our guess is spot on
            else:
                return mid