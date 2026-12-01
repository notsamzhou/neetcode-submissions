class Solution:
    def bestTeamScore(self, scores: List[int], ages: List[int]) -> int:
        
        values = [(ages[i], scores[i]) for i in range(len(scores))]

        values.sort()
        oldest = max(ages)
        print(values)

        dp = [0] * len(values)
        dp[0] = values[0][1]
        for i in range(1, len(values)):
            dp[i] = values[i][1]

            for j in range(i):
                if values[j][1] <= values[i][1]:
                    dp[i] = max(dp[i], dp[j] + values[i][1])

        return max(dp)


