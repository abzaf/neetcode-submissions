class Solution:
    def diagonalSum(self, mat: List[List[int]]) -> int:
        seen = dict()
        row = len(mat)
        col = len(mat[0])
        sum = 0

        for r in range(row):
            sum += mat[r][r]
            seen[(r,r)] = mat[r][r]
        
        c = col - 1
        for r in range(row):
            if (r,c) not in seen:
                sum += mat[r][c]
                seen[(r,c)] = mat[r][c]
            c -= 1
        
        return sum