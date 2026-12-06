class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        
        freq_map = defaultdict(int)
        most_freq = 0
        l = 0
        res = 0

        for r in range(len(s)):

            freq_map[s[r]] += 1

            if freq_map[s[r]] > most_freq:
                most_freq = freq_map[s[r]]

            while r - l + 1 - most_freq > k:
                freq_map[s[l]] -= 1
                l += 1

            res = max(res, r - l + 1)

        return res
