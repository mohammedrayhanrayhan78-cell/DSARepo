class Solution:
    def isMatch(self, s: str, p: str) -> bool:
        m, n = len(s), len(p)
        memo: dict[tuple[int, int], bool] = {}
        def dp(i: int, j: int) -> bool:
            if(i, j) in memo:
                return memo[(i, j)]
            if j == n:
                ans = i == m
            else:
                first_match = i < m and (p[j] == s[i] or p[j] == ".")
                if j + 1 < n and p[j + 1] == "*":
                    ans = dp(i, j + 2) or (first_match and dp(i + 1, j))
                else:
                    ans = first_match and dp(i + 1, j + 1)
            memo[(i, j)] = ans
            return ans
        return dp(0, 0)