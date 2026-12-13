class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        l = 0
        map = dict()

        while l < len(nums):
            diff = target - nums[l]
            if diff in map:
                return [map[diff], l]
            else:
                map[nums[l]] = l
            l += 1
        return []