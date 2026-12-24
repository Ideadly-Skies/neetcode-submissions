# import List
from typing import List

# Definition for a pair.
class Pair:
    def __init__(self, key: int, value: str):
        self.key = key
        self.value = value

    def __repr__(self):
        return f"{self.key, self.value}"

# quicksort solution
class Solution:
    def _quicksort(self, arr, s, e):
        # (0) base-case: array length of 0 or 1
        if (e - s + 1) <= 1:
            # return arr
            return arr 
    
        # init pivot and left pointer
        pivot = arr[e]
        left = s
        
        # do quicksort from start to end
        for i in range(s, e):
            # strictly less than pivot
            if (arr[i].key < pivot.key):
                # swap arr[i] and arr[left] element
                arr[i], arr[left] = arr[left], arr[i]
                
                # increment left
                left += 1

        # insert pivot into last insertion position
        arr[e] = arr[left]
        arr[left] = pivot
         
        # (1) recursive case: quick-sort on left partition
        self._quicksort(arr, s, left-1) 
         
        # (2) recursive case: quick-sort on right partition
        self._quicksort(arr, left+1, e)
        
        # return sorted array
        return arr
        
    def quickSort(self, pairs: List[Pair]) -> List[Pair]:
        # call helper function    
        return self._quicksort(pairs, 0, len(pairs)-1)
    
    
if __name__ == "__main__":
    s1 = Solution()
    print(s1.quickSort([Pair(3, "cat"), Pair(2, "dog"), Pair(3, "bird")]))
    print(s1.quickSort([Pair(5, "apple"), Pair(9, "banana"), Pair(9, "cherry"), Pair(1, "date"), Pair(9, "elderberry")]))