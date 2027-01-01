class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        seen = {}
        l = 0
        r = 0
        maxWindow = 0
        while r != len(s):
            seen[s[r]] = seen.get(s[r], 0) + 1
            if (r - l + 1) - max(seen.values()) > k:
                seen[s[l]] -= 1
                l += 1
                r += 1
            else:
                maxWindow = max(maxWindow, r - l + 1)
                r += 1
        return maxWindow