class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        answer = [1] * len(nums)
        for i in range(1, len(nums)):
            answer[i] = answer[i - 1] * nums[i - 1]
        suffix = 1
        for j in range(len(nums)-1, -1, -1):
            answer[j] *= suffix
            suffix *= nums[j]
        return answer

        