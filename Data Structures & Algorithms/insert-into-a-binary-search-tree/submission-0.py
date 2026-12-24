# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def insertIntoBST(self, root: Optional[TreeNode], val: int) -> Optional[TreeNode]:
        # (0) base-case: we have found an insertion position for our val
        if (root is None):
            # return a new TreeNode instance
            return TreeNode(val)
        
        # ---- (1) recursive-case ----
        if (val < root.val):
            # recursively search the left-subtree 
            root.left = self.insertIntoBST(root.left, val)
        
        elif (val > root.val):
            # recursively search the right-subtree
            root.right = self.insertIntoBST(root.right, val)
            
        # return root with the newly inserted element
        return root