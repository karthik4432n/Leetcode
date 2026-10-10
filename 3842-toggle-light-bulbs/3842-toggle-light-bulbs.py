class Solution:
    def toggleLightBulbs(self, a: List[int]) -> List[int]:
        s=set()
        for x in a:
            if x in s: s.remove(x)
            else: s.add(x)
        return sorted(s)