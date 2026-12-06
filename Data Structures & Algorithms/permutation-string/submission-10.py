class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(s1) > len(s2):
            return False

        target = Counter(s1)
        window = Counter()
        matches = 0
        
        l = 0
        for r, char in enumerate(s2):

            if r >= len(s1):
                if target[s2[l]] == window[s2[l]]:
                    matches -= 1

                window[s2[l]] -= 1

                if target[s2[l]] == window[s2[l]]:
                    matches += 1
                    
                l += 1

            if target[s2[r]] == window[s2[r]]:
                    matches -= 1
            window[s2[r]] += 1
            if target[s2[r]] == window[s2[r]]:
                    matches += 1

            if r == len(s1) - 1:
                matches = 0
                for ordinal in range(ord('a'), ord('z') + 1):
                    if target[chr(ordinal)] == window[chr(ordinal)]:
                        matches += 1

            if matches == 26:
                return True
            print(matches)


        return False