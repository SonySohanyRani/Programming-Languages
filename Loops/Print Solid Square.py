class Solution:
    def printSolidSquare(self, n):
        for i in range(n):
            print(" ".join(["*"] * n))