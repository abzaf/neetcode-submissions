#  1 [1 2 4 6] 1
#  prefix = [1 2 8 48]
#  postfix = [48 48 24 6]
#  output = [48 24 12 8]


class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        n = len(nums)
        output = [1] * n

        prefix = 1
        for i in range(n):
            output[i] *= prefix
            prefix *= nums[i]
        postfix = 1
        for i in range(n-1, -1, -1):
            output[i] *= postfix
            postfix *= nums[i]
        return output