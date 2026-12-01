class Solution:
    def canJump(self, nums: List[int]) -> bool:
        maxReach = 0
        currReach = 0
        for i in range(len(nums)):
            if maxReach < i:
                return False
            currReach = i + nums[i]
            if currReach < maxReach:
                continue
            else:
                maxReach = currReach
        
        return True