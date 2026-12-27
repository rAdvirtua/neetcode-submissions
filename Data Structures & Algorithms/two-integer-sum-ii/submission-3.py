class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        left = 0
        right = len(numbers)-1
        while left < right:
            total = numbers[left] + numbers[right]
            if total == target:
                return[left+1, right+1]
            low, high = left+1, right
            if total < target:
                need = target - numbers[right]

                while low < high:
                    mid = (low+high)//2
                    if numbers[mid] < need:
                        low = mid+1
                    else:
                        high = mid
                left = low
            else:
                need = target - numbers[left]
                while low < high:
                    mid = (low+high) // 2
                    if numbers[mid] <= need:
                        low = mid + 1
                    else:
                        high = mid
                right = low - 1
        return []
