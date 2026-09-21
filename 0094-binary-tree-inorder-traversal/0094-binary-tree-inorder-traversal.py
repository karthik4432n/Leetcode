class Solution:
    def inorderTraversal(self, root: Optional[TreeNode]) -> List[int]:
        ans,st=[],[]
        while root or st:
            while root:
                st.append(root)
                root=root.left
            root=st.pop()
            ans.append(root.val)
            root=root.right
        return ans