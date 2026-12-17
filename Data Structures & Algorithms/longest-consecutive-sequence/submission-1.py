class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:

        #first take the array and convert into a set since we are using HashSet

        arraySet = set(nums)

        longestLength = 0

        for n in arraySet:
            if (n-1) not in arraySet:
                length = 1

                while(n+ length) in arraySet:
                    length+=1
                longestLength = max(longestLength, length)

        return longestLength
        