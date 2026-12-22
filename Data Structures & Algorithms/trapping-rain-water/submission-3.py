class Solution:
    def trap(self, height: List[int]) -> int:
        total = 0
        maxL, maxR = height[0], height[-1]
        left, right = 0, len(height) - 1
        while left < right:
            if maxL < maxR:
                left += 1
                maxL = max(maxL, height[left])
                total += (maxL - height[left])
            else:
                right -= 1
                maxR = max(maxR, height[right])
                total += (maxR - height[right])
        return total
