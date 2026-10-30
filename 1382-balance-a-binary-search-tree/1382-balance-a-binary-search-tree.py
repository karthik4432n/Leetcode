# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def balanceBST(self, root: TreeNode) -> TreeNode:
        a = []

        def dfs(r):
            if r:
                dfs(r.left)
                a.append(r.val)
                dfs(r.right)

        dfs(root)

        def build(l, r):
            if l > r: return None
            m = (l + r) // 2
            node = TreeNode(a[m])
            node.left = build(l, m - 1)
            node.right = build(m + 1, r)
            return node

        return build(0, len(a) - 1)