class Solution:
    def partitionString(self, s: str) -> List[str]:
        st=set(); ans=[]; x=''
        for c in s:
            x+=c
            if x not in st:
                st.add(x); ans.append(x); x=''
        return ans