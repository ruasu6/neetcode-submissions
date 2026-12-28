class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        seen = set(nums)
        longest = 0
        for num in seen:
            if num-1 not in seen:
                tmp = 0
                while num + tmp in seen:
                    tmp += 1
                longest = max(tmp, longest)
        return longest