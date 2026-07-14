class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        store1 = {}

        for c in s:
            if c in store1:
                store1[c] += 1
            else:
                store1[c] = 1
        
        store2 = {}

        for c in t:
            if c in store2:
                store2[c] += 1
            else:
                store2[c] = 1
        

        for key in store1:
            res = store2.get(key, "")
            if res == "":
                return False
            else:
                if res != store1[key]:
                    return False
        
        for key in store2:
            res = store1.get(key, "")
            if res == "":
                return False
            else:
                if res != store2[key]:
                    return False
        
        return True