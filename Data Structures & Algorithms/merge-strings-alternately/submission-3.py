class Solution:
    def mergeAlternately(self, word1: str, word2: str) -> str:
        l1, l2 = len(word1), len(word2)

        i = 0
        s = []
        while i < l1 and i < l2:
            s.append(word1[i])
            s.append(word2[i])
            i += 1
        return "".join(s) + word1[i:] + word2[i:]


