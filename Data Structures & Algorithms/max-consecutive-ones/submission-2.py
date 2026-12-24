from typing import List

class Solution:
    def findMaxConsecutiveOnes(self, nums: List[int]) -> int:
        # set count and max_ones to 0 and float("-inf")
        count, max_ones = 0, float("-inf")
        
        for num in nums:
            # update max_ones and increment count 
            if num == 0:
                # update max_ones
                max_ones = max(count, max_ones)
                
                # reset count
                count = 0
                
            # continue the iteration
            else:
                # increment count
                count += 1
        
        return max(count, max_ones)