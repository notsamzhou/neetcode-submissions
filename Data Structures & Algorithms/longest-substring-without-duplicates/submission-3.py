class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:

        used = set()
        l = 0
        res = 0

        for r in range(len(s)):
            
            if s[r] in used:
                while s[l] != s[r]:
                    used.remove(s[l])
                    l += 1

                l += 1

            used.add(s[r])
            res = max(res, r - l + 1)

        return res

        