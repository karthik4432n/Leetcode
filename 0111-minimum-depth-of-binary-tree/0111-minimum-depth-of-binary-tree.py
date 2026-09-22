class Solution:
    def minDepth(self, r: Optional[TreeNode]) -> int:
        if not r: return 0
        if not r.left: return 1+self.minDepth(r.right)
        if not r.right: return 1+self.minDepth(r.left)
        return 1+min(self.minDepth(r.left),self.minDepth(r.right))