class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        res = nums[0]
        currSum = 0
        for i in range(len(nums)):
            if currSum < 0:
                currSum = 0
                # continue
            currSum += nums[i]
            res = max(res, currSum)
        
        return res