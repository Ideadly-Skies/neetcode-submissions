from typing import List

class Solution:
    def removeElement(self, nums: List[int], val: int) -> int:
        """
        utilize pointer k which points to where the next valid element should go to 
        """
        k = 0
        for i in range(len(nums)):
            if (nums[i] != val):
                # copy value to kth entry
                nums[k] = nums[i]
                
                # advance pointer forward 
                k += 1
        
        return k      

if __name__ == "__main__":
    s1 = Solution()
    print(s1.removeElement([3,2,2,3], 3))
    print(s1.removeElement([0,1,2,2,3,0,4,2], 2))
    print(s1.removeElement([0,0,2], 2))