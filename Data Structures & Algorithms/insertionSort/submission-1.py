from typing import List 

# definition of Pair
class Pair:
    # ------- constructor of Pair --------  
    def __init__(self, key: int, value: str):
        # init key and value pair
        self.key = key
        self.value = value 
    
class Solution:
    def insertionSort(self, pairs: List[Pair]) -> List[List[Pair]]:
        # to store intermediate states of the array
        res = []

        for i in range(len(pairs)):
            j = i-1
            while (j >= 0 and pairs[j].key > pairs[j+1].key):
                # perform the swap between pairs[j] and pairs[j+1] 
                pairs[j], pairs[j+1] = pairs[j+1], pairs[j]
                j -= 1

            # clone and save the entire state of the array at this point
            res.append(pairs[:])

        return res