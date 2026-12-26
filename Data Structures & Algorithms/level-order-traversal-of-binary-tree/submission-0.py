# imports
from typing import Optional, List
from collections import deque

# Definition for a binary tree node.
class TreeNode:
    # ---- constructor of TreeNode ----
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

    # ---- str repr of TreeNode ----
    def __repr__(self):
        return f"{self.val}"
    
# solution
class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        # to store the traversals for each level
        traversals = [] 
        
        # init queue with root.val and level
        level = 0  
        q = deque([(root, level)])
        
        # init dict which maps level to nodes
        level_dict = {} 
         
        # traverse through each node in the tree
        while len(q) > 0:
            # dequeue element from queue
            curr, level = q.popleft()
            
            # curr is None break 
            if curr is None:
                break 
              
            # ---- update level dict ---- 
            # set existing level list to root.val
            if level not in level_dict:
                level_dict[level] = [curr.val]
            # append to existing level list
            else:
                level_dict[level].append(curr.val)
             
            # enqueue children to queue
            if curr.left:
                # children would have a lower level than parent
                q.append((curr.left, level+1))
            if curr.right:
                # children would have a lower level than parent
                q.append((curr.right, level+1))
        
        # list comprehension to return nested list of values in dict
        return [value for value in level_dict.values()]
            
if __name__ == "__main__":
    # ---- build the tree:   4
    #                        / \
    #                       3   6
    #                          / \
    #                         5   7
    # init instances of TreeNode
    n4 = TreeNode(4)
    n3 = TreeNode(3)
    n6 = TreeNode(6)
    n5 = TreeNode(5)
    n7 = TreeNode(7)

    # make n4 the root, with 3 on the left and 6 on the right
    n4.left = n3
    n4.right = n6

    # give 6 its two children
    n6.left = n5
    n6.right = n7
    
    # run level order on n4
    s1 = Solution()
    print(s1.levelOrder(n4))