class Solution:
    def firstMissingPositive(self, nums: List[int]) -> int:
        
        n = len(nums)
        seen = [False] * n

        for num in nums:

            if num > 0 and num <= n:
                seen[num - 1] = True

        
        for num in range(1, n + 1):

            if seen[num -1] == False:
                return num

        return num + 1
