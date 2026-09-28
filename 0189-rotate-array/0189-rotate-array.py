class Solution:
    def rotate(self, a: List[int], k: int) -> None:
        k%=len(a)
        a[:]=a[-k:]+a[:-k]