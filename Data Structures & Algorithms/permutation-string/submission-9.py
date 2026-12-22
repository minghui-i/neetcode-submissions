class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:

        hashmap1 = {}
        hashmap2 = {}

        for c in s1:
            hashmap1[c] = hashmap1.get(c, 0) + 1

        ptr = 0

        while (ptr + len(s1) - 1 < len(s2)):
            for i in range(len(s1)):
                hashmap2[s2[ptr]] = hashmap2.get(s2[ptr], 0) + 1
                ptr += 1
            
            if (hashmap1.keys() != hashmap2.keys()):
                hashmap2.clear()
                ptr -= (len(s1) - 1)
                continue

            for key in hashmap1.keys():
                if (hashmap1[key] != hashmap2[key]):
                    hashmap2.clear()
                    ptr -= (len(s1) - 1)
                    break
            else:
                return True
        
        return False
