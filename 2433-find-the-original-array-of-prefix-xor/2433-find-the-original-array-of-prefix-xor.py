class Solution:
    def findArray(self, pref: List[int]) -> List[int]:
        a=[pref[0]]
        for i in range(len(pref)-1):
            a.append(pref[i]^pref[i+1])
        return a    
        