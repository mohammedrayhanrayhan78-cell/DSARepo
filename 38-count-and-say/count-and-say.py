class Solution:
    def countAndSay(self, n: int) -> str:
        s = "1"
        for _ in range(n - 1):
            parts = []
            i = 0
            length = len(s)
            while i < length:
                start = i
                while i < length:
                    start = i
                    while i < length and s[i] == s[start]:
                        i += 1
                    parts.append(str(i - start))
                    parts.append(s[start])
            s = "".join(parts)
        return s