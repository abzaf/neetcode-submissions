class Solution:
    def transpose(self, matrix: List[List[int]]) -> List[List[int]]:
        row = len(matrix)
        col = len(matrix[0])
        res = []

        for c in range(col):
            new_row = []
            for r in range(row):
                new_row.append(matrix[r][c])
            res.append(new_row)
        
        return res