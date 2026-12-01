class Solution:
    def isPowerOfFour(self, n: int) -> bool:
        '''
        n = 4^x
        '''
        while n > 1:
            if n % 4 > 0:
                return False
            n //= 4
        return n == 1

        powed = 1
        while powed < n:
            powed *= 4
        return powed == n
