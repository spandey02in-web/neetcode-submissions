# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right


class Solution:
    def isSubtree(self, root: Optional[TreeNode],
                  subRoot: Optional[TreeNode]) -> bool:

        def isSameTree(p, q):
            # Both nodes are empty
            if not p and not q:
                return True

            # One is empty or values differ
            if not p or not q or p.val != q.val:
                return False

            # Compare left and right subtrees
            return (
                isSameTree(p.left, q.left) and
                isSameTree(p.right, q.right)
            )

        # Empty subRoot is always a subtree
        if not subRoot:
            return True

        # Empty root cannot contain a non-empty subtree
        if not root:
            return False

        # Check current node and both subtrees
        if isSameTree(root, subRoot):
            return True

        return (
            self.isSubtree(root.left, subRoot) or
            self.isSubtree(root.right, subRoot)
        )
