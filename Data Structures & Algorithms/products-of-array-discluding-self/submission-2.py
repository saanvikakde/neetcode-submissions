class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:

        outputArray = []

        #loop that for each index gets product of everything left
        leftArray = []
        left = 1

        for i in range(len(nums)):
            leftArray.append(left)
            left = left * nums[i]

        #loop that for each index gets product of everything right
        rightArray = []
        right = 1

        for i in range(len(nums)-1 , -1, -1):
            rightArray.append(right)
            right = right * nums[i]
        rightArray.reverse()

        #now let's combine left and right arrays together

        for i in range(len(nums)):
            outputArray.append(rightArray[i] * leftArray[i])
        return outputArray







        