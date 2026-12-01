class Solution:
    def permuteUnique(self, nums: List[int]) -> List[List[int]]:
        
        res = []
        used = set()
        def backtrack(curr):

            if len(curr) == len(nums):
                res.append(curr.copy())
                return


            curr_used = set()

            for i in range(len(nums)):
                if i in used or nums[i] in curr_used:
                    continue

                used.add(i)
                curr_used.add(nums[i])
                curr.append(nums[i])

                backtrack(curr)

                curr.pop()
                used.remove(i)


        backtrack([])

        return res