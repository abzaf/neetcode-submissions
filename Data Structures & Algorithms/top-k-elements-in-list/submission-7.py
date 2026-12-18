class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq = dict()

        for i in nums:
            if i in freq:
                freq[i] += 1
            else:
                freq[i] = 1
        
        freqsorted = sorted(freq.items(), key=lambda pair: pair[1], reverse=True)
        return [item[0] for item in freqsorted[:k]]