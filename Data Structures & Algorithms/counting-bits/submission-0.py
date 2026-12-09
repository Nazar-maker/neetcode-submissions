class Solution:
    def countBits(self, n: int) -> List[int]:
        res = [0]*(n+1)

        for num in range(n+1):
            count = 0
            i = num
            while num:
                count += 1 if num&1 else 0
                num = num >> 1
            res[i] = count
        return res