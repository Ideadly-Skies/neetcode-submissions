from typing import Optional

# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        # internal dfs function  
        def dfs(root):
            # ---- (0) base case ----
            if root is None:
                # denoting balanced and height of tree
                return [True, 0]
            
            # ---- (1) recursive case ----
            left, right = dfs(root.left), dfs(root.right)
            balanced = left[0] and right[0] and abs(left[1] - right[1]) <= 1

            # if the entire tree is balanced at all
            return [balanced, 1 + max(left[1], right[1])]
        
        # return whether root is balanced or not 
        return dfs(root)[0] 
         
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
    
    s1 = Solution()
    print(s1.isBalanced(n4))