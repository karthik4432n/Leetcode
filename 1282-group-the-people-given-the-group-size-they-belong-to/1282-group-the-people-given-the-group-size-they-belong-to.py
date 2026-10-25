from collections import defaultdict

class Solution:
    def groupThePeople(self, groupSizes: List[int]) -> List[List[int]]:
        d = defaultdict(list)
        ans = []
        for i, x in enumerate(groupSizes):
            d[x].append(i)
            if len(d[x]) == x:
                ans.append(d[x])
                d[x] = []
        return ans