
class Solution:
    def isPrefixString(self, s, words):

        s_len = 0
        for ch in s:
            s_len += 1

        i = 0

        for word in words:
            for ch in word:

                if i >= s_len:
                    return False

                if s[i] != ch:
                    return False

                i += 1

            if i == s_len:
                return True

        return False
