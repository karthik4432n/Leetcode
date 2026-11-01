# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def recoverFromPreorder(self, traversal: str) -> Optional[TreeNode]:
        st, i = [], 0

        while i < len(traversal):
            d = 0
            while i < len(traversal) and traversal[i] == "-":
                d += 1
                i += 1

            x = 0
            while i < len(traversal) and traversal[i].isdigit():
                x = x * 10 + int(traversal[i])
                i += 1

            node = TreeNode(x)

            while len(st) > d:
                st.pop()

            if st:
                if not st[-1].left:
                    st[-1].left = node
                else:
                    st[-1].right = node

            st.append(node)

        return st[0]
