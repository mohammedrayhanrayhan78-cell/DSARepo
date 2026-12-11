class Solution:
    def myAtoi(self, s: str) -> int:
        n = len(s)
        i = 0
        while i < n and s[i] == " ":
            i += 1
        sign = 1
        if i < n and s[i] in ("+", "-"):
            if s[i] == "-":
                sign = -1
            i += 1
        num = 0
        while i < n and s[i].isdigit():
            digit = ord(s[i]) - ord("0")
            num = num * 10 + digit
            i += 1
        res = sign * num
        int_min = -(2 **31)
        int_max = 2**31 - 1
        if res < int_min:
            return int_min
        if res > int_max:
            return int_max
        return res
