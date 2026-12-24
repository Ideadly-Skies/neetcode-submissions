from typing import List

class Solution:
    def merge(self, nums1: List[int], m: int, nums2: List[int], n: int) -> None:
        # fill-in placeholder values with that of nums2
        nums1[m:] = nums2[:n]
        nums1.sort() 
         
if __name__ == "__main__":
    s1 = Solution()
    list1 = [10,20,20,40,0,0]
    list2 = [1,2]
    
    s1.merge(list1, 4, list2, 2)
    print(list1)