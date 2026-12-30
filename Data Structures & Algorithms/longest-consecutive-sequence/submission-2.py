class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:

        num_set = set(nums)

        best =0

        #first we check to see if n-1 exits; if it doesn't exist then that N is our start

        for num in num_set:

            #this will be for our start
            if (num-1) not in num_set:
                count = 1

                while (num+count) in num_set:
                    count +=1
                best = max(best, count)
        return best



        

        