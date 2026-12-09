class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        maxi = float("-inf")
        n = len(prices)
        i,j = 0,1
        pos = 0
        small = float("inf")
        large = float("-inf")
        while i<n:
            if prices[i]<small:
                small = prices[i]
            diff = prices[i] - small
            maxi = max(diff,maxi)
            large = max(large,prices[i])
            i+=1
        # if prices[0]>=large:
        #     maxi = 0
        return maxi