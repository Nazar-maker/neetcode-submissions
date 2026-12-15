class Solution:
    def reverse(self, x: int) -> int:        
        res = 0
        if x < 0:
            sign = -1
        else:
            sign = 1
        x = abs(x)
        while x != 0:
            res = res + x%10
            res = res * 10
            x = x // 10
            print(x)
        res = res//10
        res = res * sign
        if -(1 << 31) > res or res > (1 << 31) - 1:
            return 0
        return res 