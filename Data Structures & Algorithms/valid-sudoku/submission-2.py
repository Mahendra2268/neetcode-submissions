class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        s=set()
        for i in range(len(board)):
            for j in range(len(board[i])):
                a=board[i][j]
                if a==".":
                    continue
                
                r=f"r{i}:{a}"
                c=f"c{j}:{a}"
                b=f"b{i//3*3+(j//3)}:{a}"
                if r in s or c in s or b in s:
                    return False
                s.add(r)
                s.add(c)
                s.add(b)
        return True
        