class Solution:
    def hasPathSum(self, r: Optional[TreeNode], t: int) -> bool:
        if not r: return False
        if not r.left and not r.right: return r.val==t
        return self.hasPathSum(r.left,t-r.val) or self.hasPathSum(r.right,t-r.val)