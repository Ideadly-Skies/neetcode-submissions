# imports
from typing import Optional, List

# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
        
class Solution:
    def inorderTraversal(self, root: Optional[TreeNode]) -> List[int]:
        # (0) base-case: we have reached the null node
        if root is None:
            return []
        
        # traversal list to store list of traversal 
        traversals = [] 
             
        # (1) recursive case 
        # visit the left-subtree 
        traversals += self.inorderTraversal(root.left)
        
        # append root value to the traversals list
        traversals.append(root.val) 
         
        # visit the right-subtree
        traversals += self.inorderTraversal(root.right)
        
        # return the traversal lists
        return traversals