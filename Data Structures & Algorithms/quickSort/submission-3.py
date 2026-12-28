# imports
from typing import List

# Definition for a pair.
class Pair:
    # ---- Pair constructor ----
    def __init__(self, key: int, value: str):
        self.key = key
        self.value = value

    # ---- Pair string representation ----
    def __repr__(self):
        return f"{self.key, self.value}" 
    
# quicksort 
class Solution:
    # ---- (0) helper function for quickSort ----
    def _quickSort(self, pairs: List[Pair], s: int, e: int):
        # list of pair's length lte 1
        if (e - s + 1 <= 1):
            return pairs
        
        # ---- step 1: partitioning step ---- 
        # set pivot to the rightmost element
        pivot = pairs[e]
        left = s
        
        # partition: element smaller than pivot on the left side
        for i in range(s, e+1):
            if (pairs[i].key < pivot.key):
                # swap the two elements together
                pairs[i], pairs[left] = pairs[left], pairs[i]
                
                # increment left pointer
                left += 1

        # move pivot in between left & right sides
        pairs[e] = pairs[left]
        pairs[left] = pivot 
        
        # ---- step 2: recursive step ----
        self._quickSort(pairs, s, left-1) # do not include the pivot in the next partition
        self._quickSort(pairs, left+1, e) # exclude pivot
        
        # return sorted list of pair 
        return pairs
        
    # ---- (1) quickSort main function ----
    def quickSort(self, pairs: List[Pair]) -> List[Pair]:
        # call on the recursive helper function
        return self._quickSort(pairs, 0, len(pairs)-1)

if __name__ == "__main__":
    # list of Pair
    pairs = [Pair(5, "apple"), Pair(9, "banana"), Pair(9, "cherry"), Pair(1, "date"), Pair(9, "elderberry")] 

    s1 = Solution()
    print(s1.quickSort(pairs)) # print list of pairs