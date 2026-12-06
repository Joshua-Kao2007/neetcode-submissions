class Solution:
    def rob(self, nums: List[int]) -> int:
        if len(nums) == 1:
            return nums[0]
        if len(nums) == 2:
            return max(nums[0], nums[1])
        def helper(nums, i, cache):
            if i > len(nums) - 1:
                return 0
            if i == len(nums)-1:
                return nums[len(nums)-1]
            if i in cache:
                return cache[i]
            cache[i] = max(helper(nums, i+1, cache), nums[i] + helper(nums, i+2, cache))
            return cache[i]
                
        return helper(nums, 0, {})