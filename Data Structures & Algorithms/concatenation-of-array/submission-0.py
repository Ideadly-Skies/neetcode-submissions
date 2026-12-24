from typing import List

class Solution:
    def getConcatenation(self, nums: List[int]) -> List[int]:
        newNums = [0] * 2 * len(nums)
        
        for i in range(len(newNums)):
            newNums[i] = nums[i % len(nums)]
            
        return newNums
    
s1 = Solution()
print(s1.getConcatenation([1,4,1,2]))