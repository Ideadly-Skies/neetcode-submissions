# ---- (0) imports ----
from typing import List

# ---- (1) solution class ----
class Solution:
    # iterative binary search
    def _binarySearch(self, arr: List[int], target: int, left: int, right: int):
        # go from left to right
        while (left <= right):
            # compute mid value
            mid = (left + right) // 2
            
            # update left pointer
            if (arr[mid] < target):
                left = mid + 1
                
            # update right pointer
            elif (arr[mid] > target):
                right = mid - 1
            
            # target exist in the array 
            else:
                return True
        
        # target does not exist 
        return False

    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        # init row left and right pointer
        r_left, r_right = 0, len(matrix)-1

        # outer loop which encodes binary search algo for rows
        while (r_left <= r_right):
            # compute r_mid
            r_mid = (r_left + r_right) // 2
            
            # update r_right pointer to r_mid - 1
            if target < matrix[r_mid][0]:
                r_right = r_mid - 1
                
            # update r_left pointer to r_mid + 1
            elif target > matrix[r_mid][-1]:
                r_left = r_mid + 1
            
            # matrix[r_mid][0] <= target <= matrix[r_mid][-1] 
            else:
                return self._binarySearch(matrix[r_mid], target, 0, len(matrix[r_mid]) - 1)    
             
        # target element not found in the 2D array
        return False