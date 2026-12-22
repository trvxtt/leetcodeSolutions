# Last updated: 12/22/2026, 1:01:44 PM
class Solution:
    def rotate(self, matrix: list[list[int]]) -> None:
        """
        Do not return anything, modify matrix in-place instead.
        """
        n = len(matrix)
        cols = []

        for c in range(n):
            col = []
            for r in range(n-1, -1, -1):
                col.append(matrix[r][c])
            cols.append(col)

        for r in range(n):
            for c in range(n):
                matrix[r][c] = cols[r][c]

        