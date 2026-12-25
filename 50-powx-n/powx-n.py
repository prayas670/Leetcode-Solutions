
class Solution:
    def myPow(self, x,n):
        power = n

        if power < 0:
            power = -power

        ans = 1.0

        while power > 0:
            if power % 2 == 1:
                ans = ans * x

            x = x * x
            power = power // 2

        if n < 0:
            ans = 1 / ans

        return ans
