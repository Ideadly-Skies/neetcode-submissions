from typing import List

class Solution:
    def search(self, nums: List[int], target: int) -> int:
        # init left and right pointers
        l = 0; r = len(nums)-1
        
        # while pointers have not crossed
        while l <= r:
            # calculate mid
            m = (l + r) // 2
            
            # guess is lower compared to target
            if (nums[m] < target):
                # modify left pointer
                l = m + 1
            # guess is higher compared to target
            elif (nums[m] > target):
                # modify right pointer
                r = m - 1
            # we have found the number
            else:
                return m
            
        # we have not found the target
        return -1  