class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:

        frequencyDict = {}
 
    #right now we are building the hash dictionary and adding the keys and values in
        for i in range(len(nums)):

            if nums[i] not in frequencyDict:
                frequencyDict[nums[i]] = 1
            else:
                frequencyDict[nums[i]] += 1
        
        #now we must order from highest values to lowest values

        pairsSorted = sorted(frequencyDict.items(), key = lambda x: x[1] , reverse = True)

        result = []

        for pair in pairsSorted[:k]:
            result.append(pair[0])

        return result




        