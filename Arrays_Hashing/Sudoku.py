def isValidSudoku(board: list[list[str]]) -> bool:
        for i in range(9):
            seen_row=set()
            seen_coloum=set()

            for j in range(9):
                if board[i][j]!=".":
                    if board[i][j] in seen_row:
                        return False
                    seen_row.add(board[i][j])
                
                if board[j][i]!=".":
                    if board[j][i] in seen_coloum:
                        return False
                    seen_coloum.add(board[j][i])
        for r in range(0,9,3):
            for c in range(0,9,3):
                seen_sqr=set()

                for i in range(r, r+3):
                    for j in range(c, c+3):

                        if board[i][j] != ".":
                            if board[i][j] in seen_sqr:
                                return False
                            seen_sqr.add(board[i][j])
        return True
