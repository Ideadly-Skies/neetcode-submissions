from typing import List

class Solution:
    def search(self, nums: List[int], target: int) -> int:
        # initialize left and right pointers
        L = 0
        R = len(nums)-1
        
        # iterate while L <= R 
        while (L <= R):
            # calculate mid pointer
            mid = (L + R) // 2
            
            # target is in the upper half 
            if (nums[mid] < target):
                # update lower bound
                L = mid + 1
                
            # target is in the lower half
            elif (nums[mid] > target):
                # update upper bound
                R = mid - 1
                
            # we have found the target
            else:
                return mid
            
        # target does not exist in the array    
        return -1 