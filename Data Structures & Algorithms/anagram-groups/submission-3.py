class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:

    #key, value
    #sorted list of words, original words
    #return that value

        group = {}

        for str in strs:

            sortedWord = "".join(sorted(str))
        #what if we see that str in the hashtable already, then we add to already list of values
            if sortedWord in group:
                group[sortedWord].append(str)
            else:
                group[sortedWord] = [str]
        return list(group.values())

       





        