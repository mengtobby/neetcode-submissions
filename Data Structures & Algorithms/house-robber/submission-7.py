class Solution:
    def rob(self, nums: List[int]) -> int:

        n = len(nums)
        dp = [0] * (n+1)

        for i in range(n):
            dp[i+1] = max(dp[i-1], dp[i-1] + nums[i], dp[i-2] + nums[i])

        print(dp)

        return max(dp)
