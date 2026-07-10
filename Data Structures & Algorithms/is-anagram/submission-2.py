class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False 

        s_map = {}
        for s_letter in s:
            if s_letter not in s_map:    
                s_map[s_letter] = 1
            else:
                s_map[s_letter] += 1
        
        t_map = {} 
        for t_letter in t:
            if t_letter not in t_map:    
                t_map[t_letter] = 1
            else:
                t_map[t_letter] += 1

        return t_map == s_map




        