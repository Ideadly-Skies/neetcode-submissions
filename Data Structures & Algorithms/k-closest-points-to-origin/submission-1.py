from typing import List
from math import sqrt

class Solution:
    def quicksort(self, arr, s, e):
        # ---- (0) base case ---- 
        if (e - s + 1) <= 1:
            return arr
        
        # init variable
        pivot = arr[e]
        left = s

        # pivot distance to origin
        pivot_distance = (arr[e][0] ** 2) + (arr[e][1] ** 2)  
        
        # iterate from start to end 
        for i in range(s, e):
            # move to left partition strictly
            # less than pivot
            
            # curr ith element distance to origin 
            curr_distance = (arr[i][0] ** 2) + (arr[i][1] ** 2)
            
            if (curr_distance < pivot_distance):
                # swap elements pointed by i and left pointer 
                arr[i], arr[left] = arr[left], arr[i] 
                
                # increment left
                left += 1
        
        # insert pivot to last insertion location
        arr[e] = arr[left]
        arr[left] = pivot
        
        # ---- (1) recursive case ----
        self.quicksort(arr, s, left-1)
        self.quicksort(arr, left+1, e)
        
        # ---- return sorted array ----
        return arr
    
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        # iterate through each point 
        i = 0
             
        # invoke quicksort to sort distances
        self.quicksort(points, 0, len(points)-1)
        
        # return kth distance pair 
        kth_distances = points[:k]
        return kth_distances 
    
if __name__ == "__main__":
    s1 = Solution()
    print(s1.kClosest([[0,2],[2,2]], 1))
    print(s1.kClosest( points = [[2,2], [2,0], [0,2]], k = 2))