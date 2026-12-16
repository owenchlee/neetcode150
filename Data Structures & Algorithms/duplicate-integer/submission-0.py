class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        hash = {}
        for num in nums:
            hash[num] = hash.get(num, 0) + 1
            if hash[num] > 1:
                return True
        return False
        