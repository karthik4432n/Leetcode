from collections import Counter

class Solution:
    def prefixConnected(self, words: List[str], k: int) -> int:
        c=Counter(w[:k] for w in words if len(w)>=k)
        return sum(x>1 for x in c.values())