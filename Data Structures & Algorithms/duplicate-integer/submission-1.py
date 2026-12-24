class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        dupliset = set()
        for n in nums:
            if n in dupliset:
                return True
            dupliset.add(n)
        return False