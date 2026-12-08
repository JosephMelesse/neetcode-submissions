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
        row_set, column_set = set(), set()
        for r in range(len(matrix)): 
            for c in range(len(matrix[r])):
                if matrix[r][c] == 0:
                    row_set.add(r)
                    column_set.add(c)
        for r in range(len(matrix)):
            for c in range(len(matrix[r])):
                if r in row_set or c in column_set:
                    matrix[r][c] = 0

