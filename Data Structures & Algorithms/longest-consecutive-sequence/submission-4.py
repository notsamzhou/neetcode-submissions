class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        
        vals = set(nums)
        res = 0

        for val in vals:
            if val - 1 in vals:
                continue

            else:
                streak = 1
                while val + 1 in vals:
                    streak += 1
                    val += 1

                res = max(res, streak)

        return res
