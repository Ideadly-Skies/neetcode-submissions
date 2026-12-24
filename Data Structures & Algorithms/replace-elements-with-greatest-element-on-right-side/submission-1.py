from typing import List

class Solution:
    def replaceElements(self, arr: List[int]) -> List[int]:
        """
        similar to sorting the array in descending order
        """
        i = 0
        j = len(arr)-1
        greatest_so_far_idx = -1
        
        while i < len(arr):
            # (0): reset idx 
            if j <= i:
                # copy greatest element to i
                arr[i] = arr[greatest_so_far_idx]
                greatest_so_far_idx = -1 # set to smallest
                
                # update pointer 
                j = len(arr)-1
                i += 1
            
            # (1) update greatest so far index
            elif arr[j] > arr[greatest_so_far_idx]:
                greatest_so_far_idx = j
            
            # (2) don't encounter greatest so far
            else:
                j -= 1
            
        # replace with -1
        arr[-1] = -1  
         
        # [2, 4, 5, 3, 1, 2]
        #  .     . 
        return arr
    
s1 = Solution()
print(s1.replaceElements([2,4,5,3,1,2])) # [5, 2, 4, 1, 3, -1]
print(s1.replaceElements([3, 3])) # [5, 2, 4, 1, 3, -1]
print(s1.replaceElements([5, 4, 3, 2, 1])) # [5, 2, 4, 1, 3, -1]