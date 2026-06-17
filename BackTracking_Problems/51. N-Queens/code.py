class Solution(object):
    def solveNQueens(self, n):
        """
        :type n: int
        :rtype: List[List[str]]
        """
        result = []

    # Shuru mein poora board khali '.' se bhara hua hai
    board = [["."] * n for _ in range(n)]

    def backtrack(row):
        # Base Case: Agar hum 'n' rows mein queens rakh chuke hain, toh puzzle solve ho gaya!
        if row == n:
            # Board ki har row ko string mein convert kar ke result mein save karein
            formatted_board = ["".join(r) for r in board]
            result.append(formatted_board)
            return

        # Current row ke har column par queen rakh kar try karein
        for col in range(n):
            # Agar ye column ya koi diagonal block hai, toh is cell par queen nahi rakh sakte
            if col in cols or (row + col) in pos_diag or (row - col) in neg_diag:
                continue

            # Choice: Queen place karein aur sets mein record daal dein
            board[row][col] = "Q"
            cols.add(col)
            pos_diag.add(row + col)
            neg_diag.add(row - col)

            # Recursion: Agli row ke liye function call karein
            backtrack(row + 1)

            # Backtrack: Queen uthayein aur sets se record nikal dein taake naye raaste try hon
            board[row][col] = "."
            cols.remove(col)
            pos_diag.remove(row + col)
            neg_diag.remove(row - col)

    # Shuruwaati call row 0 se
    backtrack(0)

    return result