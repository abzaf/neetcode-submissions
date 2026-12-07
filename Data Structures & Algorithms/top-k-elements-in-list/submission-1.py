class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        # store nums and freq in hashmap
        # iterate map and return the k most frequent elements

        m = dict()
        l = 0

        while l < len(nums):
            if nums[l] in m:
                m[nums[l]] += 1
            else:
                m[nums[l]] = 1
            l += 1

        msorted = sorted(m.items(), key=lambda pair:pair[1], reverse=True)

        return [pair[0] for pair in msorted[:k]] 