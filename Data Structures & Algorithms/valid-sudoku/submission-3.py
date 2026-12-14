class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        
        for row in board:
            if any(val > 1 for key, val in Counter(row).items() if key != "."):
                return False

        for i in range(len(board)):
            if any(val > 1 for key, val in Counter(row[i] for row in board).items() if key != "."):
                return False

        for row in range(0, len(board), 3):
            for col in range(0, len(board), 3):
                box = (
                    board[r][c]
                    for r in range(row, row + 3)
                    for c in range(col, col + 3)
                )
            
                if any(val > 1 for key, val in Counter(box).items() if key !="."):
                    return False

        return True

        