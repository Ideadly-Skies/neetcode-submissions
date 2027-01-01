from typing import List 
from math import sqrt

class Solution:
    # calculate the distance between point and origin
    def _calculateDistance(self, point: List[int]):
        # euclidean distance formula 
        return sqrt(point[0]**2 + point[1]**2)
    
    # do quicksort algorithm 
    def _quickSort(self, points: List[List[int]], s: int, e: int):
        # base-case: one-element or empty list
        if (e - s + 1) <= 1:
            # return points arr
            return points
        
        # ---- partitioning initialization phase ---- 
        left = s
        pivot = points[e]
        
        # ---- partitioning phase ----
        for i in range(s, e):
            # perform swap
            if (self._calculateDistance(points[i]) < self._calculateDistance(pivot)):
                # swap element at the pivot with points[i]
                points[i], points[left] = points[left], points[i]
                
                # increment left pointer
                left += 1

        # ---- move the pivot in between left and right portion ----
        # insert the pivot
        points[e] = points[left] # don't include pivot in next iteration
        points[left] = pivot
        
        # ----- recursive case -----
        self._quickSort(points, s, left-1) # recurse on the left portion
        self._quickSort(points, left+1, e) # recurse on the right portion
        
        # ---- return sorted points ----
        return points 
    
    # return k closest point to origin
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        # return the first kth sorted point 
        return self._quickSort(points, 0, len(points)-1)[:k]
    
    
if __name__ == "__main__":
    # init solution array
    s1 = Solution()
    print(s1.kClosest(points = [[0,2],[2,0],[2,2]], k = 2))