# ---- (0) imports ----
from typing import List

# Definition for a pair.
class Pair:
    def __init__(self, key: int, value: str):
        self.key = key
        self.value = value

# solution class       
class Solution:
    def _quickSort(self, arr, s, e):
        # ---- base-case: elements that are less than or equal to 1 ---- 
        if (e - s + 1) <= 1:
            # return base-case
            return arr 
        
        # init pivot and left
        pivot = arr[e]
        left = s 
        
        # partitioning element that is strictly less than pivot 
        for i in range(s, e):
            # if element arr[i] strictly less than pivot
            if arr[i].key < pivot.key:
                # do swap
                arr[i], arr[left] = arr[left], arr[i]
                
                # increment left
                left += 1
        
        # insert pivot in the insertion position
        arr[e] = arr[left]
        arr[left] = pivot
        
        # ---- (1) recursive step ----
        # leave the previous pivot out of it 
        # as 
        
        # do quickSort on the left partition
        self._quickSort(arr, s, left-1)
        
        # do quickSort on the right partition
        self._quickSort(arr, left+1, e)
        
        # return sorted array
        return arr
    
    def quickSort(self, pairs: List[Pair]) -> List[Pair]:
        return self._quickSort(pairs, 0, len(pairs)-1)
    
if __name__ == "__main__":
    # init pairs
    pairs = [(3, "cat"), (2, "dog"), (3, "bird")]
    s1 = Solution()