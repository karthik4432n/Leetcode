class Solution:
    def canConstruct(self, r: str, m: str) -> bool:
        from collections import Counter
        return not (Counter(r)-Counter(m))