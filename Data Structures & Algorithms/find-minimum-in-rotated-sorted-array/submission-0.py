class Solution:
    def findMin(self, nums: List[int]) -> int:
        #use binary search
        #check each value if its smaller than the end value
        #when the value switches from larger -> smaller than end value, thats the minimum

        left = 0
        right = len(nums) - 1
        end = nums[-1]
        while left <= right:
            mid = (left + right) // 2
            if nums[mid] > end:
                left = mid + 1
            else:
                right = mid - 1
        return nums[left]
