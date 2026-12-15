class Solution:
    def reverse(self, x: int) -> int:
        if -2147483648 > x or x > 2147483647:
            return 0
        
        res = 0
        if x < 0:
            sign = False
        else:
            sign = True
        x = abs(x)
        while x != 0:
            res = res + x%10
            res = res * 10
            x = x // 10
            print(x)
        res = res//10
        if -2147483648 > res or res > 2147483647:
            return 0
        return res if sign else -1*res