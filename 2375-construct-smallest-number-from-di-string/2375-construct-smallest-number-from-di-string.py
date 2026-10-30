class Solution:
    def smallestNumber(self, pattern: str) -> str:
        s, ans = [], ""
        for i in range(len(pattern) + 1):
            s.append(str(i + 1))
            if i == len(pattern) or pattern[i] == "I":
                while s:
                    ans += s.pop()
        return ans
