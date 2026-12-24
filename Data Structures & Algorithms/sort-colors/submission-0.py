from typing import List 

class Solution:
    def sortColors(self, nums: List[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        # initialize counts to store frequency of red white blue
        counts = [0, 0, 0]
        
        # if counts with frequency of n
        for n in nums:
            counts[n] += 1
            
        # bucket-sort algorithm
        i = 0

        # iterate through idx of counts
        for n in range(len(counts)):

            # inner loop – frequency amount of time
            for _ in range(counts[n]):
                # modify the array in place
                nums[i] = n

                # increment insertion pos
                i += 1
 
# make sure that the specific portion only runs
# when executed directly
if __name__ == "__main__":
    # init nums
    nums = [1,0,1,2]
    s1 = Solution()
    
    # sort nums
    s1.sortColors(nums)
    
    # return sorted nums
    print(nums)