class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        char = {}
        res= []
        for i in nums:
            if i in char:
                char[i] +=1
            else:
                char[i] = 1
        for i in range(k):
            c = max(char.values())
            for key in char.keys():
                if char[key] == c:
                    res.append(key)
                    del char[key]
                    break
        return res
        