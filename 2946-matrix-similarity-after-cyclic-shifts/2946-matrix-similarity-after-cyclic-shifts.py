class Solution:
    def areSimilar(self, mat: List[List[int]], k: int) -> bool:
        n=len(mat[0])
        k%=n
        for i,r in enumerate(mat):
            if r!=r[k:]+r[:k] if i%2==0 else r!=r[-k:]+r[:-k]:
                return False
        return True