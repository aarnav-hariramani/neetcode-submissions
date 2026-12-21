class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        storage = {}

        for r, row in enumerate(board):
            for c, value in enumerate(row):

                if value == '.':
                    continue
                
                box = (r // 3, c // 3)

                if value not in storage:
                    storage[value] = {
                        'column': {c},
                        'row': {r},
                        'box': {box}
                    }

                elif c in storage[value]['column'] or r in storage[value]['row'] or box in storage[value]['box']:
                    return False
                
                else:
                    storage[value]['column'].add(c)
                    storage[value]['row'].add(r)
                    storage[value]['box'].add(box)

        return True
        