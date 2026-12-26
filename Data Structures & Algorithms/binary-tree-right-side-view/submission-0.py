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
    def rightSideView(self, root: Optional[TreeNode]) -> List[List[int]]:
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
        return [value[-1] for value in level_dict.values()]
            
if __name__ == "__main__":
    # ---- build the tree:   1
    #                        / \
    #                       2   3
    #                        \   \
    #                         4   5
    # init instances of TreeNode
    n1 = TreeNode(1)
    n2 = TreeNode(2)
    n3 = TreeNode(3)
    n4 = TreeNode(4)
    n5 = TreeNode(5)

    # make n1 the root, with 2 on the left and 3 on the right
    n1.left = n2
    n1.right = n3

    # 2 and 3 each have only a right child
    n2.right = n4
    n3.right = n5

    # run level order on n1
    s1 = Solution()
    print(s1.rightSideView(n1))

    # ---- example 2 ----
    # build the tree:          1
    #                         / \
    #                        2   3
    #                       /
    #                      4
    #                     /
    #                    5
    # expected right side view: [1, 3, 4, 5]
    # init instances of TreeNode
    m1 = TreeNode(1)
    m2 = TreeNode(2)
    m3 = TreeNode(3)
    m4 = TreeNode(4)
    m5 = TreeNode(5)

    # make m1 the root, with 2 on the left and 3 on the right
    m1.left = m2
    m1.right = m3

    # the left side keeps going down: 2 -> 4 -> 5, all left children
    m2.left = m4
    m4.left = m5

    # run right side view on m1
    print(s1.rightSideView(m1))
    
    print(s1.rightSideView(None))

    # ---- example 3 ----
    # build the tree:   1        root = [1, null, 2]
    #                    \
    #                     2
    # expected right side view: [1, 2]
    # init instances of TreeNode
    k1 = TreeNode(1)
    k2 = TreeNode(2)

    # 1 has no left child, only a right child
    k1.right = k2

    # run right side view on k1
    print(s1.rightSideView(k1))