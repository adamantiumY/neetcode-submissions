class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        s_dict = {letter: s.count(letter) for letter in s}
        t_dict = {letter: t.count(letter) for letter in t}

        return s_dict == t_dict
        