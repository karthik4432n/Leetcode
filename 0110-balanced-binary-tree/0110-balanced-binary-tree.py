class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        def f(r):
            if not r: return 0
            l=f(r.left)
            if l<0: return -1
            h=f(r.right)
            if h<0 or abs(l-h)>1: return -1
            return 1+max(l,h)
        return f(root)>=0