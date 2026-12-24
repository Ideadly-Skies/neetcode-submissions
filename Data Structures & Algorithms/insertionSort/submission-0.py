from typing import List

# Definition for a pair.
class Pair:
    def __init__(self, key: int, value: str):
        self.key = key
        self.value = value
        
class Solution:
    def insertionSort(self, pairs: List[Pair]) -> List[List[Pair]]:
        # array to store states
        array_states = [] 
        
        # iterate from 1 to end of array 
        for i in range(len(pairs)):
            j = i-1
            while (j >= 0) and (pairs[j].key > pairs[j+1].key):
                # swap pairs[j] and pairs[j+1] 
                temp = pairs[j]
                pairs[j] = pairs[j+1]
                pairs[j+1] = temp
                
                # decrement j
                j -= 1
                
            # clone and save the entire state of the array at res
            array_states.append(pairs[:]) 
            
        # return array states
        return array_states
               
s1 = Solution()
print(s1.insertionSort([Pair(5, "apple"), Pair(2, "banana"), Pair(9, "cherry")]))
print(s1.insertionSort([Pair(3, "cat"), Pair(3, "bird"), Pair(2, "dog")]))