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
            
            # we have found the target
            else:
                return True
        
        # we have not found the target
        return False 

    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        # init row left and right pointer
        r_left = 0
        r_right = len(matrix)-1      

        # outer loop which encodes binary search algo for rows
        while (r_left <= r_right):
            # compute r_mid
            r_mid = (r_left + r_right) // 2
            
            # run binary search on the current arr
            if (self._binarySearch(matrix[r_mid], target, 0, len(matrix[r_mid])-1)):
                return True 
            
            # update r_left pointer
            if (matrix[r_mid][0] < target):
                r_left = r_mid + 1
            elif (matrix[r_mid][0] > target):
                r_right = r_mid - 1     
             
        # target element not found in the 2D array
        return False