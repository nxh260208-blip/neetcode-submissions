class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        dict = {}
        for i in strs:
            char = {}
            for j in i :
                if j not in char :
                    char[j] = 1
                else:
                    char[j] +=1
            key = tuple(sorted(char.items()))
            if key not in dict:
                dict[key] = [i]
            else:
                dict[key].append(i)
        return list(dict.values())



            
            
                

        
            

        