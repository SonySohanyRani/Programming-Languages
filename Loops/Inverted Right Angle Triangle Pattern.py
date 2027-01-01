class Solution:
    def rightPattern(self, n: int) -> None:
        for i in range(n, 0, -1):
            print("*" * i)