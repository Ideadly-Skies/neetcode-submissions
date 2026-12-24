from typing import List 

# definition of Pair
class Pair:
    # ------- constructor of Pair --------  
    def __init__(self, key: int, value: str):
        # init key and value pair
        self.key = key
        self.value = value
        
    # ------- str __repr__ --------
    def __repr__(self):
        # return string rep of pair
        return f"({self.key}, {self.value})" 
    
class Solution:
    def insertionSort(self, pairs: List[Pair]) -> List[List[Pair]]:
        # starting with the first state as a single element is
        # sorted already 
        pairs_state = []
        
        for i in range(len(pairs)):
            j = i-1
            while (j >= 0 and pairs[j].key > pairs[j+1].key):
                # perform the swap between pairs[j] and pairs[j+1] 
                pairs[j], pairs[j+1] = pairs[j+1], pairs[j]
                j -= 1 
            
            # capture the state
            pairs_state.append(pairs[:])
             
        return pairs_state

s1 = Solution() 
print(s1.insertionSort([Pair(5, "apple"), Pair(2, "banana"), Pair(9, "cherry")]))
print(s1.insertionSort([Pair(3, "cat"), Pair(3, "bird"), Pair(2, "dog")]))