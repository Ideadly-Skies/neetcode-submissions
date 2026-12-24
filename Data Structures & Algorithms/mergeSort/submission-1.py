from typing import List

class Pair:
    def __init__(self, key: int, value: str):
        self.key = key
        self.value = value
        
    def __le__(self, other):
        if not isinstance(other, Pair):
            return NotImplemented
        return self.key <= other.key

class Solution:
    def _mergeSort(self, arr, s, e):
        # (0) base-case: if the length of the array is less than or equal to 1 
        # return the array because it's already sorted 
        if e - s + 1 <= 1:
            return arr
        
        # (1) calculate the middle index of the array 
        m = (s + e) // 2 
        
        # (2) call `mergeSort()` on the left half of the array 
        self._mergeSort(arr, s, m)
        
        # (3) call `mergeSort()` on the right half of the array 
        self._mergeSort(arr, m+1, e)
        
        # (4) merge the two sorted halves by calling `merge()` function 
        self._merge(arr, s, m , e)
        
        # (5) return sorted arr
        return arr 
          
    def _merge(self, arr, s, m, e):
        # copy sorted left & right halfs to temp arrays
        L = arr[s:m+1]
        R = arr[m+1:e+1]
        
        i = 0 # index for L
        j = 0 # index for R
        k = s # index for arr
        
        # Merge two sorted halfs into the original array
        while i < len(L) and j < len(R):
            if (L[i] <= R[j]): # compare both tuple keys 
                arr[k] = L[i]
                i += 1
            else:
                arr[k] = R[j]
                j += 1
            k += 1
        
        # One of the halfs will have elements remaining
        while i < len(L):
            arr[k] = L[i]
            i += 1
            k += 1
        while j < len(R):
            arr[k] = R[j]
            j += 1
            k += 1

    def mergeSort(self, pairs: List[Pair]) -> List[Pair]:
        """
        keep splitting the array into halves until we reach the base case then we
        two halves into sorted partition 
        """
        return self._mergeSort(pairs, 0, len(pairs)-1)
    
if __name__ == "__main__":
    s1 = Solution()
    print(s1.mergeSort([(5, "apple"), (2, "banana"), (9, "cherry"), (1, "date"), (9, "elderberry")]))