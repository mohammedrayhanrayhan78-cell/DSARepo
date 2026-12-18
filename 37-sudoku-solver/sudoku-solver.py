class Solution:
    def solveSudoku(self, board: list[list[str]]) -> None:
        """
        Do not return anything, modify board in-place instead.
        """
        digits = [str(i) for i in range(1, 10)]
        rows = [set() for _ in range(9)]
        cols = [set() for _ in range(9)]
        boxes = [set() for _ in range(9)]
        empty = []
        for r in range(9):
            for c in range(9):
                val = board[r][c]
                if val == ".":
                    empty.append((r, c))
                else:
                    b = (r // 3) * 3+ ( c // 3)
                    rows[r].add(val)
                    cols[c].add(val)
                    boxes[b].add(val)
        def backtrack(idx: int)-> bool:
            if idx== len(empty):
                return True
            best_i = idx
            best_candidates = None
            for i in range(idx, len(empty)):
                r, c = empty[i]
                b = (r // 3) * 3 + (c // 3)
                candidates = [
                    d for d in digits
                    if d not in rows[r] and d not in cols[c] and d not in boxes[b]
                ]
                if not candidates:
                    return False
                if best_candidates is None or len(candidates) < len(best_candidates):
                    best_candidates = candidates
                    best_i = i
                    if len(best_candidates) == 1:
                        break
            empty[idx], empty[best_i] = empty[best_i], empty[idx]
            r, c = empty[idx]
            b = (r // 3)*3 + (c //3)
            for d in best_candidates:
                board[r][c] = d
                rows[r].add(d)
                cols[c].add(d)
                boxes[b].add(d)
                if backtrack(idx + 1):
                    return True
                board[r][c] = "."
                rows[r].remove(d)
                cols[c].remove(d)
                boxes[b].remove(d)
            empty[idx], empty[best_i] = empty[best_i], empty[idx]
            return False
        backtrack(0)