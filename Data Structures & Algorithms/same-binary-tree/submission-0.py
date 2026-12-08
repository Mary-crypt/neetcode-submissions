class Solution:
    def isSameTree(self, p, q):
        # If both nodes are empty
        if not p and not q:
            return True

        # If only one node is empty
        if not p or not q:
            return False

        # If node values are different
        if p.val != q.val:
            return False

        # Check left and right subtrees
        return (self.isSameTree(p.left, q.left) and
                self.isSameTree(p.right, q.right))

        