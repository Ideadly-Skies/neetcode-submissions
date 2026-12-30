from typing import Optional, List

# Definition for a binary tree node
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

# ----- solution instance ----
class Solution:
    # ---- inorderTraversal ----
    def inorderTraversal(self, root: Optional[TreeNode]) -> List[int]:
        # to store traversals
        result = [] 

        # ---- recursive helper function visit ----
        def visit(node: TreeNode):
            # base-case None node
            if node is None:
                return 
            
            # recursively visit left-subtree
            visit(node.left)
            
            # append to result
            result.append(node.val)
            
            # recursively visit right-subtree
            visit(node.right)
            
        # visit root node
        visit(root)
        
        # ---- return result ----
        return result

# only runs when the script is invoked
if __name__ == "__main__":
    # init instance of Solution
    s1 = Solution()
    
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
    
    # do inorderTraversal to root node n4
    print(s1.inorderTraversal(n4))