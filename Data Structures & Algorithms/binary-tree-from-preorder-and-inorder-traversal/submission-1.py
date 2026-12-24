from typing import List, Optional

# Definition for a binary tree node.
class TreeNode:
    # ---- TreeNode constructor ----
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

class Solution:
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:
        # map each value to its inorder position
        inorder_idx = {val: i for i, val in enumerate(inorder)}

        # next preorder value to use as a root (preorder visits roots in exactly this order)
        self.pre = 0

        # build the subtree whose values are inorder[lo..hi], without slicing any list
        def build(lo: int, hi: int) -> Optional[TreeNode]:
            # base-case: empty range
            if lo > hi:
                return None

            # derive root node from the next preorder value
            root = TreeNode(preorder[self.pre])
            self.pre += 1
            mid = inorder_idx[root.val]

            # left subtree first: preorder lists the whole left subtree before the right
            root.left = build(lo, mid - 1)
            root.right = build(mid + 1, hi)
            return root

        # return constructed binary tree
        return build(0, len(inorder) - 1)
        
# invoked when the script is being run    
if __name__ == "__main__":
    s1 = Solution()
    print(s1.buildTree([1,2,3,4], [2,1,3,4]))