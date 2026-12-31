class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> bool:
        words = set(wordDict)
        lengths = {len(w) for w in words}
        dp = [False] * (len(s) + 1)
        dp[0] = True

        for i in range(1, len(s) + 1):
            for l in lengths:
                if i >= l and dp[i - l] and s[i - l:i] in words:
                    dp[i] = True
                    break

        return dp[len(s)]