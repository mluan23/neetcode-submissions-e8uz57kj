class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        # ok so we can essentially 2 nested for loops, 3
        # times
        # first pass we look at rows
        # second one we look at cols
        # third we look at boxes
        # is there way to do all in one for loop?
        # we could just do a bunch of maps

        # for the box, just just need 9 boxes.
        # sums from 0 - 8
        # i remember to get the r and c it was only ever based on c
        # however for this it should just be 9 anyways
        # we already know the row and column that we are in
        # all we have to do instead is just map that to a box
        # i think the way we have to do that is just
        # 0,1,2,3,4,5,6,7,8
        # ah it would just be r * 3 + c to get what we want
        # 0 + 2, 3 + 2, 6 + 2

        rows = defaultdict(set)
        cols = defaultdict(set)
        squares = defaultdict(set)
        for r in range(9):
            for c in range(9):
                val = board[r][c]
                if val == ".":
                    continue
                if val in cols[c]:
                    return False
                cols[c].add(val)
                if val in rows[r]:
                    return False
                rows[r].add(val)
                box_r = r // 3 * 3
                box_c = c // 3 
                print(box_r, box_c)
                if val in squares[box_r + box_c]:
                    return False
                squares[box_r + box_c].add(val)
        return True
        
