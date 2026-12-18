class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        longest = 0
        seen = set(nums)
        for num in nums:
            chain = 1
            if num-1 in seen:
                continue
            while num+1 in seen:
                num+=1
                chain+=1

            longest = max(longest, chain)
        return longest

            

        