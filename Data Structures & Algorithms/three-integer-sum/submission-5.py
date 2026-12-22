class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:

        #first we are going to sort the array which will be in O(n log n ) time

        nums.sort()
        results = []

        #fix the first number on the outer loop [since this is nested loops it will be O(N^2)]

        for i in range(len(nums)):
            #first make sure that the two numbers dont equals to each other in case of a duplicate
            if i>0 and nums[i] == nums[i-1]:
                continue
            if nums[i] >0:
                break

            left = i+1
            right = len(nums) -1

            while left < right:
                if nums[i] + nums[left] + nums[right] == 0:
                    results.append([nums[i], nums[left], nums[right]])
                    left+=1
                    right -=1

                    while left < right and nums[left] == nums[left-1]:
                        left+=1

                    
                #what if the sum is less than 0, then we need to move left pointer to the right side
                elif nums[i] +  nums[left] + nums[right] < 0:
                    left+=1
                else:
                    right-=1
                
                
        
        return results





            


        




        