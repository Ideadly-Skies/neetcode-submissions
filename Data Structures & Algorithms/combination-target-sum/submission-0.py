from typing import List

class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        # to store combinationSum res
        res = []
        
        # inner recursive function
        def dfs(i: int, curr: List[int], total: int):
            # append curr to res 
            if (total == target):
                res.append(curr.copy())
                return
            
            # impossible to find combination
            if i >= len(nums) or total > target:
                return
            
            # first decision where we include candidate 
            curr.append(nums[i])
            dfs(i, curr, total + nums[i])
            curr.pop()
            dfs(i+1, curr, total)
        
        # dfs 
        dfs(0, [], 0)
        return res