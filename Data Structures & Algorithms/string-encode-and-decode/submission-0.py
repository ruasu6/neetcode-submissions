class Solution:

    def encode(self, strs: List[str]) -> str:
        parts = []
        for word in strs:
            count = len(word)
            parts.append(str(count))
            parts.append("#")
            parts.append(word)
        encoded_string = "".join(parts)
        return encoded_string

    def decode(self, s: str) -> List[str]:
        answer = []
        i = 0
        while i < len(s):
            j = s.find("#", i)
            length = int(s[i:j])
            answer.append(s[j+1: j+1+length])
            i = j+1+length
        return answer

