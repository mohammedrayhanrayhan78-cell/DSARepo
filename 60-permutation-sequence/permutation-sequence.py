class Solution:
    def getPermutation(self, n: int, k: int) -> str:
        digits = [str(i) for i in range(1,n+1)]
        fact = [1]*n
        for i in range(1, n):
            fact[i]=fact[i-1]*i
        k-=1
        ans=[]
        for i in range(n,0,-1):
            block_size=fact[i-1]
            idx = k // block_size
            ans.append(digits.pop(idx))
            k %= block_size
        return "".join(ans)