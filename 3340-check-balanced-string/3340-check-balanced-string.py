class Solution:
    def isBalanced(self, num: str) -> bool:
        return sum(int(num[i]) * (1 if i % 2 == 0 else -1) for i in range(len(num))) == 0