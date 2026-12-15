class Solution:
    def divide(self, dividend: int, divisor: int) -> int:
        INT_MIN, INT_MAX = -(2**31), 2**31 - 1
        if dividend == INT_MIN and divisor == -1:
            return INT_MAX
        negative = (dividend<0)^(divisor < 0)
        rem, div = abs(dividend), abs(divisor)
        quotient = 0
        while rem >= div:
            temp = div
            multiple = 1
            while(temp << 1) <= rem:
                temp <<=1
                multiple <<= 1
            rem -= temp
            quotient += multiple
        result = -quotient if negative else quotient
        return max(INT_MIN, min(INT_MAX, result))