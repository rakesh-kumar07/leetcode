class Solution:
    def canAliceWin(self, n: int) -> bool:
        t = 10
        res = True
        while t>=0 and n>=0 :
            n = n-t
            t = t-1
            res = not res
        
        return res



       
        