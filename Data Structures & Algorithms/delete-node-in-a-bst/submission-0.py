# import
from typing import Optional

# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
        
class Solution:
    # ---- helper function to find minimum node ----
    def _getMinimum(self, root: TreeNode):
        # curr pointer pointing to the root
        curr = root
        
        # loop to find the minimum value 
        while (curr and curr.left):
            # keep going to the left
            curr = curr.left
            
        # return minimum node
        return curr
    
    def deleteNode(self, root: Optional[TreeNode], key: int) -> Optional[TreeNode]:
        # (0) base-case: we have reached a null node
        if root is None:
            return None
        
        # ---- (1) recursive case ----
        # target key being less than root.val
        if (key < root.val):
            # recursively search left-subtree and assign new node in place
            # of removed node
            root.left = self.deleteNode(root.left, key)
        
        # target key being greater than root.val
        elif (key > root.val):
            # recursively search right-subtree and assign new node in place
            # of removed node
            root.right = self.deleteNode(root.right, key)
            
        # we have found the node we want to remove
        else:
            # first case: one children
            if not root.left:
                # return right child
                return root.right
            elif not root.right:
                # return left child
                return root.left
            else:
                # find minimum value from the right subtree
                minimumNode = self._getMinimum(root.right)
                
                # replace current root node value with minimumNode val
                root.val = minimumNode.val
                
                # remove the minimumNode from the right subtree
                root.right = self.deleteNode(root.right, minimumNode.val)
                
        # return the modified root node
        return root