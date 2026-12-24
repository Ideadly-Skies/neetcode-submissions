from typing import List

class Solution:
    def merge(self, nums1: List[int], m: int, nums2: List[int], n: int) -> None:
        """
        Do not return anything, modify nums1 in-place instead.
        """
        # (0) "merge" step in merge-sort 
        # init pointers i, j, and k 
        i = 0
        j = 0 
        k = 0
        
        # make array copy to not interfere
        # with merge step
        nums1_copy = nums1[:]
        nums2_copy = nums2[:]
        
        # copy element to kth index
        while (i < m and j < n):
            # preserve "stability" order
            if (nums1_copy[i] <= nums2_copy[j]):
                nums1[k] = nums1_copy[i]
                
                # increment i
                i += 1
            else:
                nums1[k] = nums2_copy[j]

                # increment j
                j += 1
            
            # increment k
            k += 1
        
        # for the leftover array set it to the kth element
        # of nums1
        while (i < m):
            nums1[k] = nums1_copy[i]
            i += 1 
            k += 1
        
        while (j < n):
            nums1[k] = nums2_copy[j]
            j += 1
            k += 1
            
if __name__ == "__main__":
    s1 = Solution()
    nums1 = [10,20,20,40,0,0]
    m = 4 
    nums2 = [1,2]
    n = 2
    
    # print nums1 before the merge
    print("nums1 before the merge: ", nums1) 
        
    # merge nums1 and nums2 
    s1.merge(nums1, m, nums2, n)
    
    # print nums2 after the merge 
    print("nums1 after the merge: ", nums1) 