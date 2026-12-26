from typing import List

class Solution:
    # order of sandwiches matter (we get to student who doesn't want to eat that sandwich) 
    def countStudents(self, students: List[int], sandwiches: List[int]) -> int:
        # num of student who haven't eaten lunch 
        res = len(students)
        cnt = {}
        for s in students:
            if s not in cnt:
                cnt[s] = 0
            cnt[s] += 1

        # go through each sandwich
        for s in sandwiches:
            # student willing to eat sandwich 
            if s in cnt and cnt[s] > 0:
                res -= 1
                cnt[s] -= 1
            
            # student not willing to eat sandwich
            else:
                return res 
             
        return res
        
if __name__ == "__main__":
    s1 = Solution()
    print(s1.countStudents([1,1,0,0], [0,1,0,1]))
    print(s1.countStudents([1,1,1,0,0,1], [1,0,0,0,1,1]))