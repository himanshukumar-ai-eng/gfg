class Solution:
    def checkElements(self, start, end, arr):
        n = len(arr)
        s = set()
        for i in range(n):
            s.add(arr[i])
        for i in range(start,end + 1):
            if i not in s:
                return False
        return True
            
                    
            
                
                
                
                
        
            
            
       
