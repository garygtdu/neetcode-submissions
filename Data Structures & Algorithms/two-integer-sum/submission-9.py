class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        seen = {}
        for i, num in enumerate(nums):
            targ = target - num
            if targ in seen:
                return [seen[targ], i]
            seen[num] = i
