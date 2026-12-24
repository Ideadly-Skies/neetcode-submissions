from typing import List
from collections import deque

class Solution:
    def countStudents(self, students: List[int], sandwiches: List[int]) -> int:
        # init student linkedList
        q = deque(students) 
         
        # init sandwiches stack
        stack = sandwiches[::-1] 
        misses = 0

        while q and misses < len(q):
            if q[0] == stack[-1]:
                q.popleft(); stack.pop(); misses = 0
            else:
                q.append(q.popleft()); misses += 1
        
        return len(q)