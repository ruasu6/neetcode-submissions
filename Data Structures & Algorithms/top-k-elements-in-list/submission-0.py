class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        seen = {}
        for num in nums:
            if num in seen:
                seen[num] += 1
            else:
                seen[num] = 1
        buckets = [[] for _ in range(len(nums)+1)]
        answer = []
        for num, freq in seen.items():
            buckets[freq].append(num)
        for bucket in reversed(buckets):
            for num in bucket:
                answer.append(num)
                if len(answer) == k:
                    return answer
                