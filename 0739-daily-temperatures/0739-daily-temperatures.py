class Solution:
    def dailyTemperatures(self, a: List[int]) -> List[int]:
        ans=[0]*len(a); st=[]
        for i,x in enumerate(a):
            while st and a[st[-1]]<x:
                j=st.pop()
                ans[j]=i-j
            st.append(i)
        return ans