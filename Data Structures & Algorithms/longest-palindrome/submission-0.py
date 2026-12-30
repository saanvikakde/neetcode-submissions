class Solution:
    def longestPalindrome(self, s: str) -> int:

        count = defaultdict(int)

        res = 0

        for c in s:
            count[c] = count.get(c, 0) +1
            if count[c] % 2 ==0:
                res +=2

        for c in s:
            if count[c] % 2 ==1:
                res+=1
                break
        return res



        
        


        