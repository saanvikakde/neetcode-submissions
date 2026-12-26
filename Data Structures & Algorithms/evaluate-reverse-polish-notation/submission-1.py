class Solution:
    def evalRPN(self, tokens: List[str]) -> int:


        newStack = []

        for num in tokens:

            if num != '+' and num != '*' and num != '-' and num != '/':
                newStack.append(int(num))
            else:
                right = newStack.pop()
                left =  newStack.pop()

                if num == '+':
                    newNumber = left + right
                elif num == '-':
                    newNumber = left - right
                elif num == '*':
                    newNumber = left * right
                else:
                    newNumber = int(left/right)
            
                newStack.append(newNumber)
        return newStack.pop()
            
            

        