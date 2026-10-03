# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def sumRootToLeaf(self, r: Optional[TreeNode]) -> int:
        def f(r,x):
            if not r: return 0
            x=x*2+r.val
            if not r.left and not r.right: return x
            return f(r.left,x)+f(r.right,x)
        return f(r,0)