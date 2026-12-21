class Solution:
    def twoSum(self, arr: list[int], target: int) -> bool:
        # code here
        left = 0
        right = len(arr) - 1
        arr.sort()
        while left < right:
            total = arr[left] + arr[right]
            if total == target:
                return [arr[left] , arr[right]]
            elif total < target:
                left += 1
            else:
                right -= 1
        return []