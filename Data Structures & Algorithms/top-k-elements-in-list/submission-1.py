class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq = {}
        result = []
        for num in nums:
            if num not in freq:
                freq[num] = 0
            
            freq[num] += 1
        print("hi")
        sorted_freq = dict(sorted(freq.items(), key=lambda item: item[1], reverse=True))

        i = 0
        for key,value in sorted_freq.items():
            if i == k:
                break
            i += 1
            result.append(key)
        
        return result



            


        
        