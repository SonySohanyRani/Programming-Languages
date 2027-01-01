class Solution:
    def isPossible(self, n):
        spend = 100 - n
        if spend < 0:
            return False
        
        for y in range(spend // 7 + 1):
            remaining = spend - 7 * y
            if remaining % 3 == 0:
                return True
                
        return False