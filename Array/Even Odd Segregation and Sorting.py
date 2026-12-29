class Solution:
    def segregateEvenOdd(self, arr: list[int]) -> None:
        arr.sort(key=lambda x: (x % 2, x))