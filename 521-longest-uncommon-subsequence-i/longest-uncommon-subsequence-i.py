class Solution:
    def findLUSlength(self, a, b):
        i = 0
        while i < len(a) and i < len(b):
            i += 1

        if a == b:
            return -1

        if i == len(a):
            return len(b)

        return len(a)