# The isBadVersion API is already defined for you.
# def isBadVersion(version: int) -> bool:

class Solution:
    def firstBadVersion(self, n: int) -> int:
        # init left and right pointer
        left = 1
        right = n
        
        # while the pointers dont overlap
        while left < right:
            # pick version between left and right 
            mid = (left + right) // 2

            # mid could be the first bad one
            if (isBadVersion(mid)):
                right = mid
            # mid is good: answer is strictly after it 
            else:
                left = mid + 1
                
        # return left pointer
        return left