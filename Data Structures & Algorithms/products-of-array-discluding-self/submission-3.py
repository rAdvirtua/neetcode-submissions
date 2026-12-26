class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        prefix = []
        postfix = []
        output = []
        prefix.append(nums[0])
        postfix.append(nums[-1])
        cumulative = nums[0]
        for i in range(1,len(nums)):
            cumulative *= nums[i]
            prefix.append(cumulative)
        cumulative = nums[-1]
        for i in range(len(nums)-2, -1, -1):
            cumulative *= nums[i]
            postfix.append(cumulative)
        postfix.reverse()
        output.append(postfix[1])
        for i in range(1, len(nums)-1):
            output.append(prefix[i-1]*postfix[i+1])
        output.append(prefix[-2])
        return output
        