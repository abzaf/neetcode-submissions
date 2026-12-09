class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq = dict()

        for i in range(len(nums)):
            if nums[i] in freq:
                freq[nums[i]] += 1
            else:
                freq[nums[i]] = 1
        
        freqsort = sorted(freq.items(), key=lambda item:item[1], reverse=True)

        return [item[0] for item in freqsort[0:k]]