class Solution:
    def myPow(self, x: float, n: int) -> float:
        if n == 0: return 1.0
        if x == 0: return 0
        elif n > 0: positive = True
        else: positive = False

        res = 1
        power = abs(n)
        while power > 0:
            if power % 2 == 1: res *= x
            power = power // 2
            x = x*x
        
        return res if n > 0 else 1/res