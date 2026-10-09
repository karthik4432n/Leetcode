class Solution:
    def mergeAdjacent(self, a: List[int]) -> List[int]:
        st=[]
        for x in a:
            st.append(x)
            while len(st)>1 and st[-1]==st[-2]:
                y=st.pop()
                st[-1]+=y
        return st