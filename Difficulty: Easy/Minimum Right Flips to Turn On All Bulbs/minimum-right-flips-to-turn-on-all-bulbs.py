class Solution:

    def countFlips(self, arr):
        count = 0
        toggle = 0
        for i in range(len(arr)):
            curr = arr[i]^toggle
            if curr == 0:
                count += 1
                toggle = 1 - toggle
        return count
