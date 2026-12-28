# imports
from typing import List

# Definition for a pair.
class Pair:
    # ---- Pair constructor ----
    def __init__(self, key: int, value: str):
        self.key = key
        self.value = value
        
    # ---- str repr of Pair ----
    def __repr__(self):
        return f"{self.key, self.value}" 

# init solution w/ mergeSort method 
class Solution:
    # ---- (0) _mergeSort helper function ----
    def _mergeSort(self, pairs: List[Pair], s: int, e: int):
        # we have reached the base-case
        if (e - s + 1 <= 1):
            return pairs
        
        # The middle index of the array
        m = (s + e) // 2
        
        # sort the left half
        self._mergeSort(pairs, s, m) # not the same as the parameter of `range` f(x)
        
        # sort the right half
        self._mergeSort(pairs, m+1, e)
        
        # merge sorted halfs
        self._merge(pairs, s, m, e)

        # return sorted list of Pair
        return pairs
    
    # ---- (0) merge helper function ----
    def _merge(self, pairs: List[Pair], s: int, m: int, e: int): # Merge in-place
        # Copy the sorted left & right halfs to temp arrays
        L = pairs[s:m+1]
        R = pairs[m+1:e+1] 
        
        i = 0 # index for L
        j = 0 # index for R
        k = s # index for arr
        
        # Merge the two sorted halfs into the original array
        while (i < len(L) and j < len(R)):
            # preserve ordering and 
            if (L[i].key <= R[j].key):
                # set arr's kth element to L's ith element
                pairs[k] = L[i]
                i += 1
            else:
                # set arr's kth element to R's jth element 
                pairs[k] = R[j]
                j += 1 

            # increment kth pointer
            k += 1
            
        # clear elements from remaining halfs
        while i < len(L):
            pairs[k] = L[i]
            i += 1
            k += 1
        while j < len(R):
            pairs[k] = R[j]
            j += 1
            k += 1 
            
    # ---- (1) main function ----  
    def mergeSort(self, pairs: List[Pair]) -> List[Pair]:
        return self._mergeSort(pairs, 0, len(pairs)-1) 
    
if __name__ == "__main__":
    s1 = Solution()
    # list of Pair
    pairs = [Pair(5, "apple"), Pair(2, "banana"), Pair(9, "cherry"), Pair(1, "date"), Pair(9, "elderberry")]
    
    # merge sort the list of Pair 
    s1.mergeSort(pairs)
    
    # print sorted list of pairs
    print(pairs)