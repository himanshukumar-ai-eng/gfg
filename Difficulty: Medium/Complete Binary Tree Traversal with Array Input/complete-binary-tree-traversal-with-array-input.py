class Solution:
    def levelSort(self, arr):
        n = len(arr)
        ans = []
        i = 0
        level = 0
        while i < n:
            size = 2 ** level 
            temp = arr[i:i + size]
            temp.sort()
            ans.append(temp)
            i += size
            level += 1
        return ans
        