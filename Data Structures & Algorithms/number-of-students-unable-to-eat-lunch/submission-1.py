from typing import List
from collections import deque

class Solution:
    def countStudents(self, students: List[int], sandwiches: List[int]) -> int:
        # --- init queue with student preferences ---
        n = len(students) 
        q = deque(students)
        
        # ---- init var to store students who haven't eaten ----
        havent_eat_count = n
        
        # ---- for each sandwich top to bottom ---- 
        for sandwich in sandwiches:
            # count of students who have looked at the top of the
            # sandwich stack and did not eat  
            cnt = 0
            
            # rotate students in the queue until we find the one who wants
            # this sandwich, or until we've rotated through all remaining students
            while (cnt < n) and (q[0] != sandwich):
                curr = q.popleft()
                q.append(curr)
                cnt += 1
                
            # if a matching student is found, remove them and decrement the count of students
            # unable to eat
            if (q[0] == sandwich):
                q.popleft()
                havent_eat_count -= 1
                
            # if no one wants the sandwich after one current rotation
            # then stop the loop
            else:
                break
            
        # ---- return number of student who hasn't eat ----
        return havent_eat_count 