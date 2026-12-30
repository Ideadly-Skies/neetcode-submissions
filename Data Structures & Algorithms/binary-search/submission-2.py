from typing import List

class Solution:
    # ---- binary search recursive helper function ----
    def _binarySearch(self, nums: List[int], left: int, right: int, target: int):
        # iterative binary search
        while left <= right: 
            # calculate mid between 's' and 'e'
            mid = (left + right) // 2 
            
            # go on the right-half 
            if (nums[mid] < target):
                # update left pointer to mid+1 
                left = mid + 1
                
            # go on the left-half    
            elif (nums[mid] > target):
                # update right pointer to mid-1 
                right = mid - 1
            
            else:
                # return mid index
                return mid
        
        # target not found
        return -1
     
    # ---- main search function ---- 
    def search(self, nums: List[int], target: int) -> int:
        return self._binarySearch(nums, 0, len(nums)-1, target) 