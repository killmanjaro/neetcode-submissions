class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        set_s = {}
        set_t = {}

        # populate the s and t dict
        for i in s:
            if i in set_s:
                set_s[i] = set_s[i] + 1
            else:
                set_s[i] = 1
        
        for j in t:
            if j in set_t:
                set_t[j] = set_t[j] + 1
            else:
                set_t[j] = 1

        #print(set_s)
        #print(set_t)
        return set_s == set_t







    







        

            