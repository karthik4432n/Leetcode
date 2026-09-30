class Solution:
    def longestPalindrome(self, s: str) -> int:
        from collections import Counter
        c=Counter(s)
        return sum(x//2*2 for x in c.values()) + any(x%2 for x in c.values())