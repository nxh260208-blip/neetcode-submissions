class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        char_1 = {}
        for i in s:
            if i in char_1:
                char_1[i] +=1
            else:
                char_1[i] = 1
        char_2 = {}
        for i in t :
            if i in char_2:
                char_2[i] +=1
            else:
                char_2[i] = 1
        return char_1 == char_2
        