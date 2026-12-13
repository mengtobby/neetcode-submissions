class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:

        n = len(nums)
        freq = {}
        ans = 0
        prefix_sum = [0] * (n+1)

        for i in range(1,n+1):
            prefix_sum[i] = prefix_sum[i-1] + nums[i-1]

        for i in range(n+1):
            want = prefix_sum[i] - k
            ans += freq.get(want, 0) 
            freq[prefix_sum[i]] = freq.get(prefix_sum[i],0) + 1


        print(prefix_sum)
        print(freq)
        return ans



        



