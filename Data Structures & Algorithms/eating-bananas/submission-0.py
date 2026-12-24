from typing import List
import math

class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        # init left and right pointer
        l, r = 1, max(piles)
        res = r # max that our solution could possibly be
        
        # begin binary search algo
        while l <= r:
            k = (l + r) // 2
            hours = 0
            
            # go through every pile in the input array pile
            for p in piles:
                # compute the total hours
                hours += math.ceil(p / k)
            
            # update res
            if hours <= h:
                res = min(res, k)
                r = k-1
            else:
                # set left to k+1
                l = k+1
        
        # return res variable
        return res