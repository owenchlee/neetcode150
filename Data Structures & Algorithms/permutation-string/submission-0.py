class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        #check if s1 permutation is in s2
        #so for each window of len s1 in s2, we can check for idential hashmaps

        #cheeck if s1 longer than s2
        if len(s1) > len(s2):
            return False

        #make reference hashmap to compare to
        hashs1 = {}
        for l in s1:
            hashs1[l] = hashs1.get(l, 0) + 1

        left = 0
        right = len(s1)
        hashs2 = {}

        #check the initial window
        for i in range(len(s1)):
            hashs2[s2[i]] = hashs2.get(s2[i], 0) + 1

        while right < len(s2):
            if hashs2 == hashs1:
                return True
            hashs2[s2[right]] = hashs2.get(s2[right], 0) + 1
            hashs2[s2[left]] = hashs2.get(s2[left], 0) - 1
            if hashs2[s2[left]] <= 0:
                del hashs2[s2[left]]
            
            right += 1
            left += 1

        return hashs2 == hashs1 

        