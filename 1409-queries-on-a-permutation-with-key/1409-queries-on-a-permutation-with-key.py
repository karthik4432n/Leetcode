class Solution:
    def processQueries(self, queries: List[int], m: int) -> List[int]:
        p = list(range(1, m + 1))
        ans = []
        for x in queries:
            i = p.index(x)
            ans.append(i)
            p.pop(i)
            p.insert(0, x)
        return ans