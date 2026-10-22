class Solution:
    def pivotArray(self, nums: List[int], pivot: int) -> List[int]:
        a = [x for x in nums if x < pivot]
        b = [x for x in nums if x == pivot]
        c = [x for x in nums if x > pivot]
        return a + b + c