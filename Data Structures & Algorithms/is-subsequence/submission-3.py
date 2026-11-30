class Solution:
    def isSubsequence(self, s: str, t: str) -> bool:
        i = 0
        for l in s:
            i = t.find(l, i)
            if i == -1:
                return False
            i += 1

        return True