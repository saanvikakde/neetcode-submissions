class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:

        #let's do hash table for every row, every column and every 3x3 box

        rowHash = {}
        columnHash = {}
        boxHash = {}

        #hash table to check every row
        for r in range(9):
            for c in range(9):
                cell = board[r][c]

                if cell == ".":
                    continue
                #check if the rowhash[r] which is the values even exists
                if r not in rowHash:
                    rowHash[r] = set()
                
                if cell in rowHash[r]:
                    return False
                rowHash[r].add(cell)
        
        #hash table for checking every column
        for r in range(9):
            for c in range(9):
                cell = board[r][c]

                if cell == ".":
                    continue
                
                #check to see if column values even exits, by checking to see if the column exists
                if c not in columnHash:
                    columnHash[c] = set()
                #check to see if that cell is already in the values set of column
                if cell in columnHash[c]:
                    return False
                columnHash[c].add(cell)

                 #now check to see if there are dupes in the boxes
                boxRow = r // 3
                boxCol = c// 3

                if (boxRow,boxCol) not in boxHash:
                    boxHash[boxRow,boxCol] = set()
                #check if the cell is the values of the boxHash
                if cell in boxHash[boxRow,boxCol]:
                    return False
                boxHash[boxRow,boxCol].add(cell)
        return True
                


        
                

                









        