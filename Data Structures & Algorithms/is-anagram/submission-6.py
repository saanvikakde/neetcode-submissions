class Solution:
    def isAnagram(self, s: str, t: str) -> bool:

        if len(s) != len(t):
            return False
        
        sHash = {}
        tHash = {}
        
     

        #adding the values to each of the letters [ a: 1, b: 2, etc.]
        for i in range(len(s)):
           sHash[s[i]] = sHash.get(s[i], 0)+1
           #now do the same thing for the tHash table
           tHash[t[i]] = tHash.get(t[i], 0) +1
        
        #now we can count to see if all the values in t is the same as all the values as it is in s hashtable
        return sHash == tHash
            
        



        

        