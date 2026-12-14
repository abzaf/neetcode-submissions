class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        n = len(nums)
        pre = [1] * n
        post = [1] * n

        prefix = 1
        for i in range(n):
            pre[i] = prefix
            prefix *= nums[i]
        postfix = 1
        for i in range(n-1, -1, -1):
            post[i] = postfix
            postfix *= nums[i]
        
        output = []
        for i in range(n):
            output.append(pre[i] * post[i])
        return output