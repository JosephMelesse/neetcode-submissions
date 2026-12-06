"""
Given:
- prices : List[int]
Find:
- max_profit : int
Solution:
- use dynamic sliding window technique with two pointers
"""
class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        best, curr = 0, 0  
        for i in range(len(prices)):
            for buy_price in prices[:i]:
                curr = prices[i] - buy_price 
                if curr > best:
                    best = curr
        return best

            
        
        