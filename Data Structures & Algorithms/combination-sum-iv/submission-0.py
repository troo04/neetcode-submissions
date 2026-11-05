class Solution:
    def combinationSum4(self, nums: List[int], target: int) -> int:
        nums.sort()

        cache = {}

        def dp(i, total):
            
            if (i, total) in cache:
                return cache[(i, total)]
            
            if total == target:
                return 1
            
            if total > target:
                return 0
            
            res = 0
            for j in range(len(nums)):
                res += dp(j, total + nums[j])
            
            cache[(i, total)] = res
            return res
        
        return dp(0, 0)