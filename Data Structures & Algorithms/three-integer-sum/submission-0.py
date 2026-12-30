class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        answer = []
        nums.sort()
        for i in range(len(nums)-2):
            if nums[i] > 0:
                break
            if i > 0 and nums[i-1] == nums[i]:
                continue
            twosum = -nums[i]
            j = i + 1
            k = len(nums)-1
            while j < k:
                if nums[j] + nums[k] < twosum:
                    j += 1
                elif nums[j] + nums[k] > twosum:
                    k -= 1
                elif nums[j] + nums[k] == twosum:
                    answer.append([nums[i], nums[j], nums[k]])
                    j += 1
                    k -= 1
                    while j < k and nums[j-1] == nums[j]:
                        j += 1
                    while j < k and nums[k+1] == nums[k]:
                        k -= 1
        return answer
                