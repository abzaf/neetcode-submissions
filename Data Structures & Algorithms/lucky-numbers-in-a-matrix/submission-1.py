class Solution:
    def luckyNumbers(self, matrix: List[List[int]]) -> List[int]:
        row = len(matrix)
        col = len(matrix[0])
        rowlst = set()
        collst = set()

        for i in range(row):
            lucky = min(matrix[i])
            rowlst.add(lucky)
        
        for i in range(col):
            col_max = matrix[0][i]
            for r in range(row):
                col_max = max(matrix[r][i], col_max)
            collst.add(col_max)

        res = []
        for num in rowlst:
            if num in collst:
                res.append(num)
        
        return res
