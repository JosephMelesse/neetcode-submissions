class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        k = range(1, max(piles)+1)
        lo, hi = 0, len(k) - 1
        while lo < hi:
            time = 0
            mid = (lo + hi)//2
            for pile in piles:
                time += math.ceil(pile/k[mid])
            if time <= h:
                hi = mid
            elif time > h:
                lo = mid+1
        return k[lo]
            
