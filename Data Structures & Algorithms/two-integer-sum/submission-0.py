class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        hash = {}
        for i, num in enumerate(nums):
            goal = target - num
            if goal in hash:
                return [hash[goal], i]
            hash[num] = i
        return False
        