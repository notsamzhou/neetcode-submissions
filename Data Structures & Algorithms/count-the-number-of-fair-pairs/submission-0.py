class Solution:
    def countFairPairs(self, nums: List[int], lower: int, upper: int) -> int:
        nums.sort()
        res = 0

        for i in range(len(nums)):
            curr = nums[i]

            hi = upper - curr
            lo = lower - curr

            l = i + 1
            r = len(nums) - 1

            # Find rightmost index where nums[j] <= hi
            while l <= r:
                mid = l + (r - l) // 2

                if nums[mid] > hi:
                    r = mid - 1
                else:
                    l = mid + 1

            x = r

            l = i + 1
            r = len(nums) - 1

            # Find leftmost index where nums[j] >= lo
            while l <= r:
                mid = l + (r - l) // 2

                if nums[mid] < lo:
                    l = mid + 1
                else:
                    r = mid - 1

            y = l

            res += x - y + 1

        return res