from typing import Optional, List

# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

class Solution:
    def inorder(self, root: Optional[TreeNode]) -> List[int]:
        # (0) base-case: return empty list
        if root is None:
            return []
        
        # (1) recursive-case: inorder traversal
        traversals = [] 
        
        # visit the left-subtree
        traversals += self.inorder(root.left)
        
        # visit the current node
        traversals.append(root.val)
        
        # visit the right-subtree
        traversals += self.inorder(root.right)
        
        # return the kth smallest element
        return traversals 
    
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        # invoke traversals 
        traversals = self.inorder(root)
        
        # return kth smallest element
        return traversals[k-1] 
   
# will run when the script is invoked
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
    print(s1.kthSmallest(n4, 3)) 