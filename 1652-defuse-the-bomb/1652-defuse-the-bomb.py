class Solution:
    def decrypt(self, a: List[int], k: int) -> List[int]:
        n=len(a)
        return [sum(a[(i+j)%n] for j in range(1,k+1)) if k>0
                else sum(a[(i-j)%n] for j in range(1,-k+1))
                for i in range(n)]