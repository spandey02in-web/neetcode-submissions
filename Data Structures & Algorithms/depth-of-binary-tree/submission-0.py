# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right


class Solution:
    def maxDepth(self, root: Optional[TreeNode]) -> int:
        # Base case: empty tree
        if not root:
            return 0

        # Calculate left and right subtree depth
        leftDepth = self.maxDepth(root.left)
        rightDepth = self.maxDepth(root.right)

        # Current node + maximum subtree depth
        return 1 + max(leftDepth, rightDepth)
