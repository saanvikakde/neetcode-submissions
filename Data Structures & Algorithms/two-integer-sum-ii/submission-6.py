class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:

        left = 0
        right = len(numbers) -1

        while left < right:
            currentSum = numbers[left] + numbers[right]
            #you need to decrease the sum
            if currentSum > target:
                right -=1 #move right to left
            #you need to increase the sum
            if currentSum < target:
                left +=1 #Move left to the right
            if currentSum == target:
                return [(left+1), (right+1)]
            
                

        