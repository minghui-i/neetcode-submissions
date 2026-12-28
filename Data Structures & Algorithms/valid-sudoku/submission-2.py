class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        rows = [set() for _ in range(9)]
        columns = [set() for _ in range(9)]
        boxes = [set() for _ in range(9)]
        
        for i in range(9):
            row = rows[i]
            r = board[i]

            for s in r:
                if s in row and s != '.':
                    return False
                row.add(s)

            for j in range(9):

                column = columns[i]
                c = board[j][i]

                for s in c:
                    if s in column and s != '.':
                        return False
                    column.add(s)

        for r in range(9):
            for c in range(9):

                r_num = r // 3
                c_num = c // 3
                box_num = r_num * 3 + c_num

                if board[r][c] in boxes[box_num] and board[r][c] != '.':
                    return False
                boxes[box_num].add(board[r][c])

        return True

            


        
