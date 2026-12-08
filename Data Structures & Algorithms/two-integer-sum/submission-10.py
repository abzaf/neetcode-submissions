class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        l = 0
        seen = dict()

        while l < len(nums):
            diff = target - nums[l]
            if diff in seen:
                return [seen[diff], l]
            else:
                seen[nums[l]] = l
                l += 1

        return []