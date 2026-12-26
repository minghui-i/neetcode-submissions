from collections import defaultdict
class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        map1 = defaultdict(int)
        map2 = defaultdict(int)

        for c in s:
            map1[c] += 1

        for c in t:
            map2[c] += 1

        if map1.keys() != map2.keys():
            return False

        for key in map1.keys():
            if (map1[key] != map2[key]):
                return False

        return True
        
        