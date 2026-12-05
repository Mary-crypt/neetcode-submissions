class Solution:
    def maxDepth(self, root):
        # Base case: empty tree
        if root is None:
            return 0

        # Find the depth of the left subtree
        left_depth = self.maxDepth(root.left)

        # Find the depth of the right subtree
        right_depth = self.maxDepth(root.right)

        # Return the larger depth + 1 for the current node
        return 1 + max(left_depth, right_depth)