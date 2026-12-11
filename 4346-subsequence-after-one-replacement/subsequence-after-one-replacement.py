class Solution:
    def canMakeSubsequence(self, s: str, t: str) -> bool:
        n, m = len(s), len(t)
        if n > m:
            return False

        prefix = [m] * n
        j = 0
        for i in range(n):
            while j < m and t[j] != s[i]:
                j += 1
            if j == m:
                break
            prefix[i] = j
            j += 1

        if prefix[n - 1] < m:
            return True

        suffix = [-1] * n
        j = m - 1
        for i in range(n - 1, -1, -1):
            while j >= 0 and t[j] != s[i]:
                j -= 1
            if j < 0:
                break
            suffix[i] = j
            j -= 1

        for i in range(n):
            left_bound = prefix[i - 1] if i > 0 else -1
            right_bound = suffix[i + 1] if i < n - 1 else m
         
            if left_bound < m and right_bound >= 0 and left_bound + 1 < right_bound:
                return True

        return False