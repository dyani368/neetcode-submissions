class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if not nums:
            return 0
        
        max_len = 1
        ns = set(nums)

        for num in ns:
            if num-1 not in ns:
                count = 1
                while num+count in ns:
                    count += 1
                max_len = max(max_len, count)
        
        return max_len
            

        
            
        
        


         
        



        