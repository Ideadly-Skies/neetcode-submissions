# The isBadVersion API is already defined for you.
# def isBadVersion(version: int) -> bool:

class Solution:
    def firstBadVersion(self, n: int) -> int:
        # init boundary pointers
        low = 1
        high = n
        
        # iterate while low <= high 
        while (low < high):
            # calculate mid between low and high
            mid = (low + high) // 2
            
            # bad version
            if (isBadVersion(mid)):
                # update high pointer accordingly 
                high = mid 
            # good version
            else: 
                # update low pointer accordingly
                low = mid + 1
            
        # return low boundary pointer
        return low