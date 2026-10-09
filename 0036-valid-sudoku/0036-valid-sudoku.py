class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        r, c, b = set(), set(), set()

        for i in range(9):
            for j in range(9):
                v = board[i][j]
                if v == '.':
                    continue

                box = (i // 3, j // 3)
                if (i, v) in r or (j, v) in c or (box, v) in b:
                    return False

                r.add((i, v))
                c.add((j, v))
                b.add((box, v))

        return True