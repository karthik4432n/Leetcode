class Solution:
    def sortedArrayToBST(self, a: List[int]) -> Optional[TreeNode]:
        if not a: return None
        m=len(a)//2
        r=TreeNode(a[m])
        r.left=self.sortedArrayToBST(a[:m])
        r.right=self.sortedArrayToBST(a[m+1:])
        return r