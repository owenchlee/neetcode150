class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        left, right = 0, len(numbers) - 1
        ret = []
        while left < right:
            if left == right:
                right += 1
            sum = numbers[left] + numbers[right]
            if sum == target:
                ret.append(left+1)
                ret.append(right+1)
                return ret
            elif sum < target:
                left += 1
            else:
                right -= 1
        