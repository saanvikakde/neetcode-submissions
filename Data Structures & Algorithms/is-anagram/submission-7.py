class Solution:
    def isAnagram(self, s: str, t: str) -> bool:

        if len(s) != len(t):
            return False

        #build the hash table for S- letter, freq
        hashS = {}

        for i in range(len(s)):
            hashS[s[i]] = hashS.get(s[i], 0) +1


        #build hash table for T- letter, freq
        hashT = {}

        for i in range(len(t)):
            hashT[t[i]] = hashT.get(t[i], 0) +1

        #then we compare both and return True if they equal, and false if not

        return hashS== hashT

        