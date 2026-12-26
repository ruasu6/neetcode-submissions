class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        seen = {}
        for word in strs:
            count = [0] * 26
            for char in word:
                count[ord(char) - ord("a")] += 1
            count = tuple(count)
            if count in seen:
                seen[count].append(word)
            else:
                seen[count] = [word]
        return list(seen.values())
        