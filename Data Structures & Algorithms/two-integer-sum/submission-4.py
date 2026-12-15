class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:

        #since O(n) for time complexity we can use hash table lookup

        #let's build the hash table

        seen = {}

        # 3: 0, 4: 1,

        for i,x in enumerate(nums):
            complement = target - x

            if complement in seen:
                return [seen[complement],i  ]
            
            seen[x] = i




    
        