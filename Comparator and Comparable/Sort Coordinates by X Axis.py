class Solution:
    def coordinatesSort(self, arr: list["Point"]) -> None:
        arr.sort(key=lambda p: (p.x, p.y))
