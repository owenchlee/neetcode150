class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        #k is rate of eating
        #for each pile, the time it takes is amount//k (+ 1) IF amount % k != 0
        #to find the rate of eating required binary search, with slowest possible being min and fastest being max
        
        small = 1
        large = max(piles)
        lowestMid = large
        while small <= large:
            mid = (small + large)//2
            time = 0
            for amount in piles:
                time += amount//mid
                if amount % mid != 0:
                    time += 1
            if time <= h:
                lowestMid = min(lowestMid, mid)
                large = mid - 1
            else:
                small = mid + 1
        return lowestMid