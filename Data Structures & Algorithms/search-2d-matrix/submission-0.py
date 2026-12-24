from typing import List

class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        # init row boundary pointers 
        r_L = 0
        r_R = len(matrix)-1
        
        # iterate until row boundary pointers overlap
        while r_L <= r_R:
            # compute mid row boundary pointers
            r_mid = (r_L + r_R) // 2
            
            # init matrix[r_mid] boundary pointers
            c_L = 0
            c_R = len(matrix[r_mid])-1
            
            # do binary search 
            while c_L <= c_R:
                # compute mid matrix[r_mid] pointer
                c_mid = (c_L + c_R) // 2
                
                # our guess is too low
                if (matrix[r_mid][c_mid] < target):
                    # update c_L accordingly
                    c_L = c_mid + 1
                    
                # our guess is too high
                elif (matrix[r_mid][c_mid] > target):
                    # update c_R accordingly
                    c_R = c_mid - 1
                    
                # we have found the element
                else:
                    return True # early return
                
            # our guess for this partition is too low
            if (matrix[r_mid][0] < target):
                # update r_L accordingly
                r_L = r_mid + 1
                
            # our guess for this partition is too high
            elif (matrix[r_mid][0] > target):
                # update r_R accordingly
                r_R = r_mid - 1
        
        # element does not exist
        return False

# runs when this file is invoked
if __name__ == "__main__":
    s1 = Solution()
    print(s1.searchMatrix(matrix = [[1,2,4,8],[10,11,12,13],[14,20,30,40]], target = 10)) 
    print(s1.searchMatrix(matrix = [[1,2,4,8],[10,11,12,13],[14,20,30,40]], target = 15)) 