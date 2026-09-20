class Solution:
    def spiralOrder(self, a: List[List[int]]) -> List[int]:
        ans=[]
        while a:
            ans += a.pop(0)
            if a and a[0]:
                for r in a:
                    ans.append(r.pop())
            if a:
                ans += a.pop()[::-1]
            if a and a[0]:
                for r in a[::-1]:
                    ans.append(r.pop(0))
        return ans