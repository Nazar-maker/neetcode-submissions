class Solution:
    def isHappy(self, n: int) -> bool:
        seen = set()
        while n != 1:
            if n in seen:
                return False
            seen.add(n)
            temp = 0
            for digit in list(str(n)):
                temp += int(digit) ** 2
            n = temp
            print(n)
            
        return True