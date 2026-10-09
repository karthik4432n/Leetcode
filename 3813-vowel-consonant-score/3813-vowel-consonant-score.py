class Solution:
    def vowelConsonantScore(self, s: str) -> int:
        v=sum(c in 'aeiou' for c in s)
        n=sum(c.isalpha() and c not in 'aeiou' for c in s)
        return v//n if n else 0