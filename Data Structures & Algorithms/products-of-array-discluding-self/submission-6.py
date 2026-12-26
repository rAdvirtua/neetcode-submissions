class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        n = len(nums)
        res = [1]*n
        left,right= 1,1
        for i, e in enumerate(nums):
            res[i] = left
            left *= e
        for i in range(n-1, -1, -1):
            res[i] *= right
            right *= nums[i]
        return res