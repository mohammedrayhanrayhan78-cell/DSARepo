class Solution:
    def singleNumber(self, nums: list[int]) -> int:
        result = 0
        for bit in range(32):
            bit_sum = 0
            for num in nums:
                if(num>>bit)&1:
                    bit_sum+=1
            if bit_sum % 3!=0:
                if bit == 31:
                    result -= 1<<31
                else:
                    result |= 1<<bit
        return result