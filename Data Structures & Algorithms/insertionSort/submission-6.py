from typing import List

# Definition for a pair.
class Pair:
    # ---- pair constructor ----
    def __init__(self, key: int, value: str):
        self.key = key
        self.value = value
        
    # ---- to represent Pair string representation ----
    def __repr__(self):
        # string representation of Pair
        return f"{self.key, self.value}"

class Solution:
    def insertionSort(self, pairs: List[Pair]) -> List[List[Pair]]:
        # to store insertion sort states
        states = [] 
        
        # iterate from the beginning of pairs arr to the end
        for i in range(len(pairs)):
            j = i - 1
            # iterate from j all the way to the front of arr
            while (j >= 0 and pairs[j+1].key < pairs[j].key):
                # perform swap 
                pairs[j], pairs[j+1] = pairs[j+1], pairs[j]
                
                # decrement idx j
                j -= 1
            
            # append to states state after insertion
            states.append(pairs[:])
            
        # return states     
        return states
    
if __name__ == "__main__":
    # init list of Pair
    pairs = [Pair(5, "apple"), Pair(2, "banana"), Pair(9, "cherry")]
    
    # instantiate solution instance
    s1 = Solution()
    print(s1.insertionSort(pairs))