class Solution:
    def climbStairs(self, n: int) -> int:
        def helper(n: int, cache: dict[int,int]) -> int:
            if n in cache:
                return cache[n]
            if n <=2 and n >= 0:
                return n
            cache[n] = helper(n-1, cache) + helper(n-2, cache)
            return cache[n]
        return helper(n, {})