class Solution:
    def addStrings(self, num1: str, num2: str) -> str:
        i, j = len(num1) - 1, len(num2) - 1
        c = 0
        ans = []

        while i >= 0 or j >= 0 or c:
            s = c
            if i >= 0:
                s += ord(num1[i]) - ord('0')
                i -= 1
            if j >= 0:
                s += ord(num2[j]) - ord('0')
                j -= 1

            ans.append(chr(s % 10 + ord('0')))
            c = s // 10

        return "".join(reversed(ans))