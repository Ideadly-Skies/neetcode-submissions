class Solution:
    def findMaxConsecutiveOnes(self, nums: List[int]) -> int:
        maxCount = count = 0
         
        for num in nums:
            if num:
                count += 1
            else: 
                maxCount = max(maxCount, count)
                count = 0
        
        return max(maxCount, count) 