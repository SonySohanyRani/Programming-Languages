class Solution:
    def arrayTraversalReverse(self, arr, n):
        for i in range(n - 1, -1, -1):
            print(arr[i], end=" ")