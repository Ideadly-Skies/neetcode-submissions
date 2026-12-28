# import typing
from typing import List

# class Pair
class Pair:
    # ---- Pair constructor ----
    def __init__(self, key: int, value: str):
        self.key = key
        self.value = value
    
    # ---- Pair repr ----
    def __repr__(self):
        return f"{self.key, self.value}" 
        
# class solution which encodes insertionSort
class Solution:
    def insertionSort(self, pairs: List[Pair]) -> List[List[Pair]]:
        # states list to store different state during insertion
        states = []
        
        # iterate from the beginning to end of list 
        for i in range(len(pairs)):
            j = i-1
        
            # iterate from j all the way back to the beginning of list
            while (j >= 0 and pairs[j].key > pairs[j+1].key):
                # perform swap
                pairs[j], pairs[j+1] = pairs[j+1], pairs[j]  

                # decrement j
                j -= 1
                
            # append state after each insertion to states
            states.append(pairs[:])
        
        # return states
        return states
    
if __name__ == "__main__":
    # init Solution instance
    s1 = Solution()
    
    # init list of Pair
    pairs = [Pair(5, "apple"), Pair(2, "banana"), Pair(9, "cherry")]
    print(s1.insertionSort(pairs))