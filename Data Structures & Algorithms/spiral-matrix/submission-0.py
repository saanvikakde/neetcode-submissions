class Solution:
    def spiralOrder(self, matrix: List[List[int]]) -> List[int]:

        top = 0 
        bottom = len(matrix) -1 #2
        left = 0
        right = len(matrix[0])-1 #2

        output = []

        #first edge case is we stop when top, bottom, left, and right are equal to each other

        while top <= bottom and left <=right:
            
            #top row sweep
            col = left
            while col <= right:
                 output.append(matrix[top][col])
                 col +=1
                
            #update indices
            top+=1
            

            #right row sweep
            row = top
            while row <= bottom:
                output.append(matrix[row][right])
                row+=1
            
            #update indices
            right -= 1
                
            #bottom row sweep
            if top <= bottom and left <= right:
                col = right
                while col >= left:
                    output.append(matrix[bottom][col])
                    col-=1

                    
                #update indices
                bottom-=1

                #left row sweep and back to top
                row = bottom 
                while row >=top:
                    output.append(matrix[row][left])
                    row-=1
                left+=1
        return output


            









        