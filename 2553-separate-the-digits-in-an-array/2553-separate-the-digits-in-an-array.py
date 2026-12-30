from typing import List
class Solution:
    def separateDigits(self, nums: List[int]) -> List[int]:
        n = len(nums)
        ans = []
        for i in range(n - 1, -1, -1):
            x = nums[i]          
            while x > 0:
                ans.append(x % 10)  
                x //= 10            
        ans.reverse()
        return ans