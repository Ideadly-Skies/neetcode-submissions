# import Optional
from typing import Optional

# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
        
class Solution:
    def hasPathSum(self, root: Optional[TreeNode], targetSum: int) -> bool:
        # ---- (0) base-case ----
        # base-case: null-node
        if not root:
            return False

        # we have reached leaf node
        if (not root.left and not root.right):
            # we found the targetSum
            if ((targetSum - root.val) == 0):
                return True
             
        # ---- (1) recursive case ----
        # recursive case: left-subtree
        if self.hasPathSum(root.left, targetSum-root.val):
            return True
        
        # recursive case: right-subtree
        if self.hasPathSum(root.right, targetSum-root.val):
            return True
        
        # no pathSum equalling targetSum
        return False
    
if __name__ == "__main__":
    s1 = Solution()
    # init node1 with value of 1 and left & right pointer
    node1 = TreeNode(1, TreeNode(2), TreeNode(3))
    
    # print output of hasPathSum
    print(s1.hasPathSum(node1, 3))