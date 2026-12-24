from typing import List

class Solution:
    def replaceElements(self, arr: List[int]) -> List[int]:
        # init greatestElement var 
        greatestElement = -1 
        
        # iterate from right to left 
        for i in range(len(arr)-1, -1, -1):
            # store arr[i] to temp 
            temp = arr[i]
            
            # store greatestElement to arr[i] 
            arr[i] = greatestElement
            
            # update greatestElement
            greatestElement = max(temp, greatestElement)
            
        return arr
    
if __name__ == "__main__":
    s1 = Solution() 
    print(s1.replaceElements([2,4,5,3,1,2]))