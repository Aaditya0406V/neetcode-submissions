class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        sum = 0
        n = len(nums)
        maxi = float("-inf")
        for i in nums:
            sum = sum + i
            maxi = max(sum,maxi)
            if sum<0:
                sum = 0
        return maxi