class Solution:
    def countDominantNodes(self, root: Optional[TreeNode]) -> int:
        def dfs(node):
            if not node:
                return float('-inf'), 0
            a, x = dfs(node.left)
            b, y = dfs(node.right)
            m = max(node.val, a, b)
            return m, x + y + (node.val == m)
        return dfs(root)[1]