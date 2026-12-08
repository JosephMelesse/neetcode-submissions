"""
given:
- matrix : List[List[int]]
find:
- zero out the row and column of an element that's 0
soln:
- matrix traversal
"""
class Solution:
    def setZeroes(self, matrix: List[List[int]]) -> None:
        marks = []
        for r in range(len(matrix)): 
            for c in range(len(matrix[r])):
                if matrix[r][c] == 0:
                    marks.append((r,c))
        for mark in marks:
            r, c = mark[0], mark[1]
            for i in range(len(matrix)):
                matrix[i][c] = 0
            for j in range(len(matrix[r])):
                matrix[r][j] = 0

