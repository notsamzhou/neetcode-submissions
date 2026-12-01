class Solution:
    def lastStoneWeightII(self, stones: List[int]) -> int:
        
        total = sum(stones)
        target = total // 2

        cache = {}
        def dp(i, remaining):

            if i < 0 or remaining == 0:
                return remaining
            

            if (i, remaining) in cache:
                return cache[(i, remaining)]

            res = dp(i - 1, remaining)
            if stones[i] <= remaining:
                res = min(res, dp(i - 1, remaining - stones[i]))


            cache[(i, remaining)] = res
            return res
            
        return total - 2 * (target - dp(len(stones) - 1, target))
