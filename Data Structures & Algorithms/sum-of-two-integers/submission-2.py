class Solution:
    def getSum(self, a: int, b: int) -> int:
        res = 0
        carry = 0
        c = 0
        mask = 0xFFFFFFFF
        while c < 32:
            digit1 = a & 1
            digit2 = b & 1
            curr = digit1 ^ digit2 ^ carry
            carry = (digit1 & digit2) | (carry & (digit1 ^ digit2))
            # if digit1 ^ digit2 ^ carry: 
            #     carry = 0
            # else:
            #     carry = 1
            if curr:
                res = res | (1 << c)
            c += 1
            a = a >> 1
            b = b >> 1
            print(a)
            print(b)
        if res > 0x7FFFFFFF:
            res = ~(res ^ mask)
        
        return res