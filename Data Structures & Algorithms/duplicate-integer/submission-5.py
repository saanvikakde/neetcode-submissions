class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:

        #make a hash set and the have i seen this in the hash set before
        counts = set()

        for num in nums:
            if num in counts:
                return True

            counts.add(num)
        return False



       

        