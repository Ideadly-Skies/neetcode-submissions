# ---- (0) imports ----
from typing import List

# ---- (1) Class Solution ----
class Solution:
    # return all possible subset that we could create from input nums w/o duplicate
    def subsets(self, nums: List[int]) -> List[List[int]]:
        # nums input = [1, 2, 3]
        # output = [[], [1], [2], [1,2], [3], [1,3], [2,3], [1,2,3]]
        res = []

        # array data structure to build subset
        subset = [] 
        
        # dfs recursive helper function   
        def dfs(i: int):
            """
            `i` will tell us which index we are making the decision on
            """
            # we are out of bounds
            if (i >= len(nums)):
                # copy by value to res
                res.append(subset.copy()) 
                return
            
            # decisions to include nums[i]
            subset.append(nums[i])
            dfs(i + 1) 
            
            # decision NOT to include nums[i]
            subset.pop()
            dfs(i + 1)
            
        # call our function
        dfs(0)
        return res