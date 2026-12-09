class Solution:
    def reverseBits(self, n: int) -> int:
        res = 0
        c = 0
        while n:
            res = res << 1
            res = res | n&1
            c+=1
            n = n >> 1

        return res << (32-c)