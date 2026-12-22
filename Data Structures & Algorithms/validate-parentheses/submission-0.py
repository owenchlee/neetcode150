class Solution:
    def isValid(self, s: str) -> bool:
        pair = {")": "(", "]": "[", "}": "{"}
        if len(s) % 2 != 0:
            return False
        stack = []
        for b in s:
            if b in pair:
                if not stack:
                    return False
                if stack[-1] != pair[b]:
                    return False
                else:
                    stack.pop()
                    continue
            stack.append(b)
        return not stack
            
            
            
