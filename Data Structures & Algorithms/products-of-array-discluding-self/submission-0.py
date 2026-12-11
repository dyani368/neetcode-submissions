class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        n = len(nums)
        output = [0]*n

        dp1 = [1]*n
        dp2 = [1]*n

        dp1[0] = nums[0]
        dp2[0] = nums[n-1]
        for i in range(1,n):
            dp1[i] = nums[i]*dp1[i-1]
            dp2[i] = nums[n-i-1]*dp2[i-1]

        output[0] = dp2[n-2]
        output[n-1] = dp1[n-2]
        
        for i in range(1,n-1):
            output[i] = dp1[i-1] * dp2[n-2-i]
        
        return output
        