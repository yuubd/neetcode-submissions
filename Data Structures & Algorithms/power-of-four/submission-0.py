class Solution:
    def isPowerOfFour(self, n: int) -> bool:
        '''
        n = 4^x
        '''
        powed = 1
        while powed < n:
            powed *= 4
        return powed == n 
