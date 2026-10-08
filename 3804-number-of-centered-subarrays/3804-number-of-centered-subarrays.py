class Solution:
    def centeredSubarrays(self, a: List[int]) -> int:
        ans=0
        for i in range(len(a)):
            st=set(); s=0
            for j in range(i,len(a)):
                s+=a[j]
                st.add(a[j])
                ans+=s in st
        return ans