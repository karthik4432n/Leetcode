class Solution:
    def passwordStrength(self, password: str) -> int:
        ans = 0
        for c in set(password):
            if c.islower():
                ans += 1
            elif c.isupper():
                ans += 2
            elif c.isdigit():
                ans += 3
            else:
                ans += 5
        return ans