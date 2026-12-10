class Solution:
    def arrangeCoins(self, n: int) -> int:
        i=1
        while True:
            x=i**2+i
            if (x/2)<=n:
                i+=1
            else:
                return i-1