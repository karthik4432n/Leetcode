class Solution:
    def minOperations(self, a: List[int], b: List[int]) -> int:
        virelantos={x for x,y in zip(a,b) if x!=y}
        return len(virelantos)