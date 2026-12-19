class Solution:
    def transpose(self, matrix: List[List[int]]) -> List[List[int]]:
        new = []
        row = len(matrix)
        col = len(matrix[0])

        for c in range(col):
            new_row = []
            for r in range(row):
                new_row.append(matrix[r][c])
            new.append(new_row)
        return new