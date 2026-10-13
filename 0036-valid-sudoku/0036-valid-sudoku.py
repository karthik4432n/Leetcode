class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        from collections import defaultdict
        r, c, b = defaultdict(set), defaultdict(set), defaultdict(set)

        for i in range(9):
            for j in range(9):
                x = board[i][j]
                if x == '.':
                    continue
                k = (i//3, j//3)
                if x in r[i] or x in c[j] or x in b[k]:
                    return False
                r[i].add(x)
                c[j].add(x)
                b[k].add(x)

        return True