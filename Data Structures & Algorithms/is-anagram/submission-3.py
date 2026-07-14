class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        counts = {}
        count = 0

        for char in s:
            if char not in counts:
                counts[char] = 1
            else:
                counts[char] += 1

        for char in t:
            if char not in counts:
                return False
            elif counts[char] > 0:
                counts[char] -= 1
                count += 1
        return count == len(s) and count == len(t)