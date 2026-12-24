from typing import List

# Definition for a pair.
class Pair:
    def __init__(self, key: int, value: str):
        self.key = key
        self.value = value
    
    def __repr__(self):
        return f"({self.key}, {self.value})" 
    
class Solution:
    def _merge(self, arr, start, mid, end):
        """
        Merge the two sorted halves of the array 
        """
        # copy the sorted left and right halves 
        # into both L and R
        L = arr[start:mid+1]
        R = arr[mid+1: end+1]
        
        # declare and init pointers
        i = 0     # start at 0
        j = 0     # start at 0
        k = start # index of array
        
        # while loop
        while (i < len(L) and j < len(R)):
            # current element at left-portion smaller
            if (L[i].key <= R[j].key):
                # set element pointed to by 'k' to L[i]
                arr[k] = L[i]
                
                # increment both i and k pointer forward 
                i += 1
            else:
                # set element pointed to by 'k' to L[j]
                arr[k] = R[j]
                
                # increment both j and k pointer forward
                j += 1
            k += 1
        
        # there's going to be some "leftover" index
        # (0): either i 
        while (i < len(L)):
            # set kth index of arr to L[i] 
            arr[k] = L[i]
            
            # increment both k and i pointer forward
            i += 1
            k += 1 

        # (1): or j
        while (j < len(R)):
            # set the kth index of array to R[j]
            arr[k] = R[j]
            
            # increment both k and j pointer forward
            j += 1
            k += 1
            
    def _merge_sort(self, arr, start, end):
        """
        merge sort algorithm that is going to be two branches of recursion.
        Now into this merge sort function, we are passing in the starting index,
        ending index, as well as the array that we are actually going to be sorting.
        """
        # (0) base-case: check if array is empty or
        # consist of one element only 
        if (end - start + 1 <= 1):
            return arr
        
        # ----- (1) recursive case -----
        # calculate middle index
        mid = (start + end) // 2
        
        # recurse on left portion of arr 
        self._merge_sort(arr, start, mid) 
        
        # recurse on right portion of arr 
        self._merge_sort(arr, mid+1, end) 

        # TO-DO: merge the two halves of the arr
        self._merge(arr, start, mid, end)
        
        # return sorted array
        return arr
            
    
    def mergeSort(self, pairs: List[Pair]) -> List[Pair]:
        return self._merge_sort(pairs, 0, len(pairs)-1)