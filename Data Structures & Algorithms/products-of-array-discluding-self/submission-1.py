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
        
        for i in range(n):
            left = dp1[i-1] if i>0 else 1
            right = dp2[n-2-i] if i<n-1 else 1

            output[i] = left * right
        
        return output
        