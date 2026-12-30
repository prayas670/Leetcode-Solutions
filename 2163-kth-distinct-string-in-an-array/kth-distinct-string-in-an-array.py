class Solution:
    def kthDistinct(self, arr, k):
        for i in range(len(arr)):
            count = 0

            for j in range(len(arr)):
                if arr[i] == arr[j]:
                    count += 1

            if count == 1:
                k -= 1

                if k == 0:
                    return arr[i]

        return ""