class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:

        di = [(-1,0), (1,0), (0,-1), (0,1)]

        row = len(board)
        col = len(board[0])

        vis = set()

        def dfs(r, c, s):

            # Base condition: entire word matched
            if s == len(word):
                return True

            # Boundary and visited checks
            if (r < 0 or r >= row or
                c < 0 or c >= col or
                (r,c) in vis):
                return False

            # Character mismatch
            if board[r][c] != word[s]:
                return False

            # Mark visited
            vis.add((r,c))

            # Explore neighbors
            for ir, ic in di:
                nr = r + ir
                nc = c + ic

                if dfs(nr, nc, s+1):
                    return True

            # Backtracking
            vis.remove((r,c))

            return False

        for i in range(row):
            for j in range(col):

                if dfs(i, j, 0):
                    return True

        return False