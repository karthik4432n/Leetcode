class Solution:
    def findSubstring(self, s: str, words: List[str]) -> List[int]:
        from collections import Counter

        n, m = len(words), len(words[0])
        d = Counter(words)
        ans = []

        for i in range(len(s) - n * m + 1):
            c = Counter()
            for j in range(i, i + n * m, m):
                w = s[j : j + m]
                c[w] += 1
                if c[w] > d[w]:
                    break
            else:
                ans.append(i)

        return ans
