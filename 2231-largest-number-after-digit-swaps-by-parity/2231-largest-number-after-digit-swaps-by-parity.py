class Solution:
    def largestInteger(self, num: int) -> int:
        a = list(str(num))
        for i in range(len(a)):
            for j in range(i + 1, len(a)):
                if int(a[i]) % 2 == int(a[j]) % 2 and a[j] > a[i]:
                    a[i], a[j] = a[j], a[i]
        return int(''.join(a))