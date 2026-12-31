class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        left = 0
        sub = set()
        longest = 0
        for right in range(len(s)):
            while s[right] in sub:
                sub.remove(s[left])
                left += 1

            sub.add(s[right])
            longest = max(longest, right - left)
        
        return min(len(s), longest + 1)
            
        