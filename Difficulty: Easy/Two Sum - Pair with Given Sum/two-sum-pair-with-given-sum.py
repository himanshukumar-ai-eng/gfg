class Solution:
    def twoSum(self, arr: list[int], target: int) -> bool:
        left = 0
        right = len(arr) - 1
        arr.sort()
        while left < right:
            total = arr[left] + arr[right]
            if total == target:
                return True
                
                
            elif total < target:
                left += 1
            else:
                right -= 1
                
        
    