from typing import List
from math import sqrt

# ---- solution class ----
class Solution:
    # helper 1: calculate distance between point and origin
    def _calculateDistance(self, point: List[int]):
        # sqrt(x^2 + y^2)
        return sqrt(point[0]**2 + point[1]**2)
    
    # helper 2: quicksort recursive helper function
    def _quickSort(self, points: List[List[int]], s: int, e: int):
        # base-case: empty array or array consisting of one element
        if (e - s + 1 <= 1):
            return points
        
        # ---- partitioning step -----
        # partitioning setup
        pivot = points[e]
        left = s # initialize left pointer with s
        
        # partitioning step
        for i in range(s, e):
            # element less than pivot, swap
            if (self._calculateDistance(points[i]) < self._calculateDistance(pivot)):
                # swap with element pointed to by left
                points[left], points[i] = points[i], points[left]
                
                # increment left pointer
                left += 1 
        
        # swap pivot between left and right portion
        points[e] = points[left] 
        points[left] = pivot
         
        # ----- recursive step ---- 
        self._quickSort(points, s, left-1) 
        self._quickSort(points, left+1, e)
        
        # ---- return sorted array ----
        return points
         
    # use quicksort algorithm to calculate kth closest point to origin
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        # call on the quicksort recursive helper function
        return self._quickSort(points, 0, len(points)-1)[:k] 
   
# run when the script is being invoked     
if __name__ == "__main__":
    # init solution instance 
    s1 = Solution()
    print(s1.kClosest(points = [[0,2],[2,2]], k = 1)) 
    print(s1.kClosest(points = [[0,2],[2,0],[2,2]], k = 2)) 